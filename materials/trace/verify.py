# SPDX-License-Identifier: Apache-2.0
"""Offline structural and checksum checks. Treat all recorded commands as inert data."""
from collections import Counter
from datetime import datetime, timedelta, timezone
from hashlib import sha256
from pathlib import Path
import csv
import json
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def require(ok, message):
    if not ok:
        raise ValueError(message)


def records(name):
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def check_files():
    expected = {}
    for line in (ROOT / "SHA256SUMS").read_text("utf-8").splitlines():
        digest, name = line.split("  ", 1)
        require(re.fullmatch("[0-9a-f]{64}", digest) and name not in expected, "bad manifest")
        expected[name] = digest
    files = {}
    for p in ROOT.rglob("*"):
        require(not p.is_symlink(), "unexpected symlink")
        if p.is_file() and p != ROOT / "SHA256SUMS":
            files[p.relative_to(ROOT).as_posix()] = sha256(p.read_bytes()).hexdigest()
    require(files == expected, "file set or SHA-256 mismatch in materials")
    require({f for f in files if f.startswith("submission/")} == {"submission/README.md"},
            "unexpected contents of submission/")
    require(not any(f.endswith((".lean", ".olean", ".export", ".zip", ".pdf")) for f in files),
            "unexpected private or binary file")
    return len(files)


def timestamp(s):
    require(s.endswith("Z"), "missing UTC timestamp")
    return datetime.fromisoformat(s[:-1] + "+00:00")


def check_safe_fields(r):
    """Check known repeated payloads independently of the stream digest."""
    private = "[withheld: private environment or context]"
    passage = "[withheld: third-party passage]"
    i = int(r["id"].split("-E")[1])
    if i == 19:
        require(private in r["input"], "local directory query")
    if i == 20:
        require(r["items"][1] == {"text": private}, "directory response")
    if i == 21:
        require(r["aggregated_output"] == private and private in r["command"][-1],
                "command response")
    if i in {14779, 14785, 14791, 14799, 14802}:
        items = r["items"]
        require(len(items) > 1 and re.fullmatch(
            r"Script completed\nWall time [0-9.]+ seconds\nOutput:\n", items[0]["text"])
            and all(item == {"text": passage} for item in items[1:]), "external response")
    if i in {14806, 14808, 14809, 14810, 14811, 14812, 14814}:
        command = r["command"][-1]
        require(len(command) < 180 and ("printf %s '" + passage + "' >") in command,
                "embedded file body")
    if r["kind"] == "connector":
        if r["tool"] == "github.fetch_workflow_job_logs":
            require(r["result"] == private, "job log")
        if r["tool"] in {"github.search_issues", "github.fetch_issue",
                         "github.fetch_issue_comments", "github.fetch_file"}:
            def check_nested(v):
                if isinstance(v, dict):
                    for key, value in v.items():
                        if key in ("body", "body_text", "body_html", "content", "patch", "diff"):
                            require(not value or value == passage, "nested body")
                        check_nested(value)
                elif isinstance(v, list):
                    for child in v:
                        check_nested(child)
            check_nested(r["result"])


def check_repeated_fields(r):
    """Regression checks on selected fields, independent of the file digests."""
    i = int(r["id"].split("-E")[1])
    external = "[withheld: third-party passage]"
    private = "[withheld: private environment or context]"
    for index in {9232: (1,), 9478: (6,), 9496: (2, 4)}.get(i, ()):
        require(r["items"][index]["text"] == external, "external extract")
    if i in (13188, 13190, 14400, 14401):
        value = (r["aggregated_output"] if r["kind"] == "command"
                 else r["items"][1 if i == 13190 else 2]["text"])
        marker = external if i in (13188, 13190) else private
        require(marker in value and len(value.splitlines()) < (20 if i in (13188, 13190) else 40),
                "mixed command output")
    if i in (14403, 14688):
        require(r["items"][2 if i == 14403 else 1]["text"] == "[withheld: tool directory]",
                "tool directory")
    if i in (14451, 14452):
        message = r["input"]["message"] if i == 14451 else r["text"]
        require(private in message and "HTTP 403" in message, "permission message")



def check_markers(r, ledger):
    """Match placeholders to ledger fields and categories, including nested copies."""
    for key, value in r.items():
        text = json.dumps(value, ensure_ascii=False) if isinstance(value, (dict, list)) else str(value)
        if "[withheld:" not in text and "<" not in text:
            continue
        markers = re.findall(r"\[withheld: ([^\]]+)\]|<([A-Z][A-Z-]+)>", text)
        if markers:
            require(r["id"] in ledger, "missing redaction entry")
            row = ledger[r["id"]]
            require(key in row["changed_fields"].split(","), "missing redacted field")
            reasons = set(row["redactions_or_normalizations"].split(" | "))
            require(all((a or b) in reasons for a, b in markers), "missing redaction category")



def main():
    count = check_files()
    sessions = records("sessions.tsv")
    parts = records("parts.tsv")
    media = records("media.tsv")
    ledger = records("omissions.tsv")
    by_event = {row["event"]: row for row in ledger}
    require([s["session"] for s in sessions] == ["S02"], "sessions")
    require(sorted(p["file"] for p in parts) == sorted(p.name for p in HERE.glob("*.jsonl")), "segments")
    require([p["file"] for p in parts] == [f"S02-{i:02}.jsonl" for i in range(1, 5)], "S02 parts")
    published = timestamp("2026-12-17T11:37:42Z")
    release_commit = "491af594b721ffba63fe45f33a5d164229caa956"
    info = json.loads((ROOT / "record.json").read_bytes())
    trace = info["trace"]
    require(info["proof_release"] == "v1.1.1" and
            info["proof_commit"] == "d5998bff926a5b1699957d0890698728ab9c7822", "checker input pin")
    require(trace["through_release"] == "v1.0.0" and trace["release_commit"] == release_commit
            and timestamp(trace["published_utc"]) == published, "historical release")
    require(trace["session"] == "S02" and trace["sessions"] == 1 and trace["events"] == 15220
            and trace["first_event"] == "S02-E00001" and trace["last_event"] == "S02-E15220", "scope")
    stream_hash = sha256()
    phases = Counter()
    num_items = 0
    kinds = {}
    views = {}
    shown = {}
    times = []
    totals = Counter()
    for s in sessions:
        sid = s["session"]
        selected = [x for x in parts if x["file"].startswith(sid + "-")]
        require(len(selected) == int(s["files"]), "missing part")
        prev = None
        turn = 0
        active = False
        outputs = Counter()
        counts = Counter()
        for i, p in enumerate(selected, 1):
            require(p["file"] == f"{sid}-{i:02}.jsonl", "part sequence")
            data = (HERE / p["file"]).read_bytes()
            require(p["sha256"] == sha256(data).hexdigest() and int(p["bytes"]) == len(data), "part digest")
            stream_hash.update(data)
            rows = [json.loads(x) for x in data.splitlines()]
            require(len(rows) == int(p["events"]) and rows[0]["id"] == p["first_event"]
                    and rows[-1]["id"] == p["last_event"], "part bounds")
            for r in rows:
                k, eid = r["kind"], r["id"]
                counts["events"] += 1
                require(eid == f"{sid}-E{counts['events']:05}", "event sequence")
                kinds[eid] = k
                check_safe_fields(r)
                check_repeated_fields(r)
                check_markers(r, by_event)
                now = timestamp(r["time"])
                require(prev is None or prev <= now, "time order")
                if prev is None:
                    require(r["time"] == s["first_utc"], "session start")
                prev = now
                if k == "task_started":
                    require(not active, "nested turn")
                    turn += 1
                    active, start = True, now
                require(active and r["turn"] == turn, "turn sequence")
                if k == "task_complete":
                    active = False
                    times.append((start, now))
                counts[k] += 1
                if k == "assistant":
                    phases[r["phase"]] += 1
                if eid == "S02-E15218":
                    require(k == "tool_output" and r["call"] == "S02-C04373" and
                            release_commit in json.dumps(r) and now > published, "release check")
                if eid == "S02-E15219":
                    require(k == "assistant" and r["phase"] == "final_answer" and
                            "v1.0.0" in r["text"], "closing response")
                if k == "tool_call":
                    require(r["call"] == f"{sid}-C{counts[k]:05}", "call sequence")
                    outputs[r["call"]] = 0
                if k == "tool_output":
                    require(r["call"] in outputs, "unknown call")
                    outputs[r["call"]] += 1
                    require(r["part"] == outputs[r["call"]], "out-of-order output")
                    num_items += len(r["items"])
                    for item in r["items"]:
                        if "frame" in item:
                            require(item["frame"] not in shown, "duplicate frame")
                            shown[item["frame"]] = item["image"]
                if k == "image_view":
                    require(r["frame"] not in views, "duplicate view")
                    views[r["frame"]] = (eid, r["image"])
                if k == "command" and r["status"] == "failed":
                    counts["failed_commands"] += 1
        require(not active and prev == timestamp(s["last_utc"]), "session closure")
        require(all(outputs.values()), "call missing outputs")
        for col, key in zip("events turns user assistant calls output_events commands failed_commands".split(),
                            "events task_started user assistant tool_call tool_output command failed_commands".split()):
            require(int(s[col]) == counts[key], sid + " " + col)
        totals.update(counts)
    require([totals[k] for k in "events task_started task_complete user assistant tool_call tool_output command failed_commands".split()]
            == [15220, 2, 2, 9, 497, 4373, 4408, 5538, 586], "coverage mismatch")
    require(num_items == 13240 and phases == {"commentary": 463, "async": 32, "final_answer": 2},
            "message or output-item totals")
    require([totals[k] for k in ("connector", "image_view", "web", "sleep", "file_change")]
            == [112, 185, 59, 32, 3], "subordinate records")
    require(stream_hash.hexdigest() == trace["jsonl_sha256"] ==
            "71cc7d653880877bfcc892252c784109d859f937fdb6aba27754087da68bff3c", "redacted stream")
    require(len(ledger) == 12778 and len(ledger) == len(set(x["event"] for x in ledger)), "duplicate ledger row")
    freq = Counter()
    for x in ledger:
        require(kinds[x["event"]] == x["kind"], "ledger join")
        freq.update(x["redactions_or_normalizations"].split(" | "))
    require(dict(freq) == {x["category"]: int(x["events"]) for x in records("counts.tsv")}, "ledger counts")
    require(len(views) == len(shown) == len(media) == 185, "views")
    kept = set()
    for j, row in enumerate(media, 1):
        path = row["file_or_reason"]
        require(j == int(row["frame"]) and views[j] == (row["event"], path) and shown[j] == path, "media join")
        if path.startswith("[withheld:"):
            require(row["bytes"] == "0" and row["sha256"] == "-", "withheld media")
        else:
            require(path == f"media/{j:03}.png", "media path")
            raw = (HERE / path).read_bytes()
            require(len(raw) == int(row["bytes"]) and sha256(raw).hexdigest() == row["sha256"], "media digest")
            kept.add(path)
    require(len(kept) == 167 and kept == {x.relative_to(HERE).as_posix() for x in (HERE / "media").glob("*")},
            "unexpected media")
    require(times == [(timestamp("2026-12-16T14:16:30.228Z"), timestamp("2026-12-17T07:04:16.767Z")),
                      (timestamp("2026-12-17T07:13:05.578Z"), timestamp("2026-12-17T11:38:16.241Z"))],
            "turn bounds")
    beijing = timezone(timedelta(hours=8))
    for mark, at in (("start", times[0][0]), ("end", times[1][1])):
        require(timestamp(trace[mark + "_utc"]) == at and
                trace[mark + "_beijing"] == at.astimezone(beijing).isoformat(timespec="milliseconds"),
                "time zone conversion")
    active = sum((finish - start for start, finish in times), timedelta())
    require(active == timedelta(milliseconds=76377202) and trace["active_ms"] == 76377202, "elapsed time")
    for row in info["local_observations"]:
        path = row["stdout"]
        require(path in {"check_output.txt", "check_output.default-1800.txt", "check_output.wrapper-420.txt"},
                "unknown output")
        raw = (ROOT / path).read_bytes()
        require(sha256(raw).hexdigest() == row["stdout_sha256"], "observation digest")
        if row["verdict"] is not None:
            require(json.loads(raw) == row["verdict"], "observation JSON")
    success = json.loads((ROOT / "check_output.txt").read_bytes())
    default = json.loads((ROOT / "check_output.default-1800.txt").read_bytes())
    require(success["valid"] is True and (success["level"], success["milestone"], success["score"]) == ("A", "L4", 1)
            and "21031s" in success["message"], "local extended result")
    require(default["valid"] is False and default["score"] is None and "timeout" in default["message"]
            and "1800s" in default["message"], "standalone timeout")
    require((ROOT / "check_output.wrapper-420.txt").read_text().strip() == "checker timed out", "wrapper timeout")
    print(f"OK. {count} hashed files and 15,220 events through v1.0.0. Recorded work time: {active}.")
    print("4373 calls, 4408 outputs, 5538 commands including 586 failures, 167 PNGs, 18 withheld frames.")
    print("Three local result records checked. No Lean, checker or transcript command executed.")


if __name__ == "__main__":
    main()
