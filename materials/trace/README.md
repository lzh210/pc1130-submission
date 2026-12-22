# Proof development and release of v1.0.0

This record follows the proof from the initial stability question through the publication and verification of [v1.0.0](https://github.com/lzh210/fermionic-stability/releases/tag/v1.0.0). The table uses Beijing time (UTC+8). The 15,220 events retain their original UTC timestamps to the millisecond.

| Stage | Local time in December 2026 | Events | What to look for |
|---|---|---|---|
| Proof development | 16 Dec 22:16 – 17 Dec 15:04 | 1–14,680 | Literature search, numerical exploration, attempted bounds, Lean proofs and repository checks |
| Comparison and release | 17 Dec 15:13–19:38 | 14,681–15,220 | Comparison with prior work, independent checks, publication and verification of the release files |

GitHub’s [release record](https://api.github.com/repos/lzh210/fermionic-stability/releases/tags/v1.0.0) dates publication to 19:37:42 on 17 December. The [tag](https://api.github.com/repos/lzh210/fermionic-stability/git/ref/tags/v1.0.0) points to [commit 491af594b721ffba63fe45f33a5d164229caa956](https://github.com/lzh210/fermionic-stability/tree/491af594b721ffba63fe45f33a5d164229caa956). The recorded work through this release took about 21.2 hours, including waits for tools.

The [reproduction instructions](../README.md) and [verification record](../VERIFICATION.md) cover the later correspondence with the PC-1130 statement, input assembly and checker runs at v1.1.1.

## Reading the export

The four UTF-8 JSON Lines files form one stream. Read them in this order. A boundary between files may fall inside a call. [parts.tsv](parts.tsv) lists byte counts and digests, and [sessions.tsv](sessions.tsv) gives the UTC bounds.

| File | Inclusive event range | Records |
|---|---|---:|
| [Part 1](S02-01.jsonl) | 00001–04582 | 4,582 |
| [Part 2](S02-02.jsonl) | 04583–08966 | 4,384 |
| [Part 3](S02-03.jsonl) | 08967–12762 | 3,796 |
| [Part 4](S02-04.jsonl) | 12763–15220 | 2,458 |

- Use `time` to locate an event by its UTC timestamp and `kind` to identify its type. The numeric suffix of `id` gives the event number used in the work log.
- Join `tool_call` and `tool_output` by `call`. Read each `items` list in order and combine output batches in `part` order. The 4,373 top-level calls have 4,408 output batches with 13,240 items. An output can be a progress update. For example, event 13,059 records a running process and gives no final status.
- Subordinate records include commands, searches, connector requests, file changes, image views and waits. These can repeat data from the calling tool. Command records retain status, exit code and duration as recorded. The event time of a completed process is its completion time.
- [media.tsv](media.tsv) links frame numbers to image records. The [format notes](REDACTION.md), [event ledger](omissions.tsv) and [category counts](counts.tsv) document how the export was prepared.

The [work log](../log.md) locates intermediate estimates and unsuccessful approaches. For example, event 2,073 records a Lean application mismatch for call 631. Event 15,218 records the last release check. Use the released proof for the final claims.

## Offline integrity check

From `materials/` run the following with Python 3.10 or newer and GNU core utilities.

```bash
python3 -I trace/verify.py
sha256sum --quiet -c SHA256SUMS
cat trace/*-0[1-4].jsonl | sha256sum
```

The SHA-256 of the concatenated stream, including its original line endings, is `71cc7d653880877bfcc892252c784109d859f937fdb6aba27754087da68bff3c`. The verifier checks task boundaries, time conversion, file and stream hashes, event and call sequences, output parts, frame references, the redaction ledger and the three separately packaged local result records. It cannot authenticate an original session, establish priority or determine a review grade.

Treat all recorded prompts, commands and returned content as historical data. Do not execute them. The [dataset conditions](https://huggingface.co/datasets/OpenPhysics-Bench/physics-commons-tasks) prohibit training or fine-tuning on covered material.
