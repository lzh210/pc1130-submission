# PC-1130 verification record

**The unmodified registered checker accepted the only target in a local run with `LEAN_CHECK_TIMEOUT=86400`.** It took 21,031 seconds (5 h 50 min 31 s). The default standalone and packaged runs timed out. The local output level `A` does not determine the contribution grade.

The [research trajectory](trace/README.md) documents the original proof through v1.0.0. The checker runs below used v1.1.1, which includes the Lean bridge to the registered PC-1130 statement.

## Independent review status

OpenRSI-Physics approved reconstruction by the reviewers using their authorized copy and the pinned repository. The team agreed to use the **unmodified registered checker** with a **12-hour (43,200-second) verification budget** on its cluster. This is a planned independent run. No output from that run is available here. The authors’ successful run used an 86,400-second ceiling. No change to either packaged timeout is implied.

The [complete checker stdout](check_output.txt) has SHA-256 `ac11dcc8301a5c2746be684c7dd6503944ccc1d9b02b0cf657739234ad0fa802`. The JSON is reproduced verbatim.

```json
{"valid": true, "level": "A", "milestone": "L4", "score": 1, "message": "accepted 1/1: ['stability_of_fermi_mixture']; time all:21031s"}
```

## Inputs

- Project [v1.1.1](https://github.com/lzh210/fermionic-stability/tree/d5998bff926a5b1699957d0890698728ab9c7822), commit `d5998bff926a5b1699957d0890698728ab9c7822`.
- Authorized task `PC-001130` at [c8eaa2a](https://huggingface.co/datasets/OpenPhysics-Bench/physics-commons-tasks/tree/c8eaa2a1b604f4106a012d66f660644cbb6a8568/tasks/PC-001130), identical task tree at [dae5be2](https://huggingface.co/datasets/OpenPhysics-Bench/physics-commons-tasks/tree/dae5be249ad02623ba54ac2201d97532e498ae38/tasks/PC-001130). Both root Git tree IDs are `76792591cc6dfc4cc7b65af48f6a9904a9e8f46e`.
- Registered `tests/verifier/check.py` SHA-256 `6d3f6b06c2f5f512f67eb0608f3c4be72e510e5cd9789aa38db96e57c721db23`.
- Authorized `Challenge.lean` SHA-256 `4229da59f931f954e1d5a37b3cbd7eab5cbbbc62fa3f06df592639f81769d909`.
- Private `submission/Solution.lean` SHA-256 `21583f35d0c86178ddbbb7d522e8763228d0998e155d1d393f12283032a4f0ba`. The one-file proof has 1,012,974 bytes against the 2,000,000-byte cap. It was reconstructed twice and compared byte for byte. No edits were made to the task, registered checker or released proof.
- Both ordinary runs generated the same 174,173,226-byte challenge export as the [earlier independent comparison](https://github.com/lzh210/fermionic-stability/blob/d5998bff926a5b1699957d0890698728ab9c7822/pc1130/standalone.txt), SHA-256 `472a1535ee32a6d9ce1175d4828b5738eec8e0e9eadbd550e936bc0dbbee4370`.

## Procedure and limits

The task's local instructions specify `python3 -I verifier/check.py /workspace/submission` from the tests directory. It runs Lake's comparator on freshly built modules. The proof must elaborate, agree with the specified target and dependencies, use only the permitted axioms, and pass the Lean default kernel replay. The permitted axioms are `propext`, `Quot.sound` and `Classical.choice`. For a single target there is no multi-target partial-credit fallback. A successful Python exit alone is insufficient.

| Layer | Limit and interpretation |
|---|---|
| Problem metadata | 120 seconds in the YAML metadata. The local Python entry points use their own limits. |
| Packaged test | `test.sh` runs `run_check.py`, which gives the checker 420 seconds and supplies a fresh environment. It does not pass on a caller's extended comparator timeout. A timeout here is a verifier error. |
| Task execution | The task describes a 720-second verifier budget and no network. The 21,600-second agent budget concerns solution construction. |
| Registered standalone checker | 1,800 seconds by default for the joint comparator process. The optional `LEAN_CHECK_TIMEOUT` changes this inner allowance for a separate local run. It cannot extend the packaged deadline. |

## Local outcomes

| Mode | Result |
|---|---|
| Packaged `/bin/bash /tests/test.sh` with RSI isolation | **Timed out** on 19 Dec 2026 from 16:19:22 to 16:26:22 UTC. Outer exit 1 after 420.26 s. The sole [stdout line](check_output.wrapper-420.txt) was `checker timed out`. No reward, no checker JSON, empty sandbox fault record. |
| Registered checker, default | **Timed out.** Ran 19 Dec 2026, 16:10:49–16:40:49 UTC, 1,800.52 s wall time. Python exit 0. The [default output](check_output.default-1800.txt) reports `valid=false`, zero accepted targets, and no score or milestone. |
| Registered checker, 10,800 seconds, ordinary Bubblewrap | Interrupted. The terminal session ended with status 143 before the checker wrote any verdict. |
| Registered checker, 86,400 seconds, RSI isolation, first attempt | Interrupted. The terminal session ended with status 143 before the checker wrote any verdict. |
| Registered checker, 86,400 seconds, RSI isolation, persistent run | **Passed.** Ran 19 Dec 2026, 17:45:26–23:35:57 UTC, 21,031.37 s wall time. Exit 0, 1/1 accepted, `valid=true`, level `A`, milestone `L4`, score 1. Empty stderr and sandbox fault record. |

The last row used the registered Python entry point directly with its supported timeout setting and the official isolation utilities. It did not go through `run_check.py`. The JSON level and milestone belong to that local invocation. The result does not show that the proof fits either default deadline, and the packaged timeout gives no reward.

### Independent comparison of the fresh exports

The successful run built both source files from scratch. During this run we computed SHA-256 on the two completed exports before the checker removed its temporary directory. Both match [the previously replayed exports](https://github.com/lzh210/fermionic-stability/blob/d5998bff926a5b1699957d0890698728ab9c7822/pc1130/standalone.txt).

| Export | Bytes | SHA-256 |
|---|---:|---|
| Challenge | 174,173,226 | `472a1535ee32a6d9ce1175d4828b5738eec8e0e9eadbd550e936bc0dbbee4370` |
| Solution | 520,332,572 | `65e5b2843606dc30aa56e1c6c438f51f8375a177007089d8e36f0592f2d51ed9` |

The challenge build logged its expected placeholder warning. The solution had 34 warnings, including 28 deprecations and two unused-tactic messages. No solution warning mentioned `sorry`. Acceptance rests on the checker’s comparison of elaborated statements, permitted-axiom check and kernel replay. The hash comparison is an additional check of consistency.

## Environment and replication

The build reproduced the supplied environment in a private root filesystem. Docker and Podman were unavailable. The exact Ubuntu 24.04 linux/amd64 layer was extracted from the pinned image index `sha256:fe81560990fae86dc4743202b2cb4d3df98d0bcf949173cecef15ce1127ef852`. The build used user namespaces and Bubblewrap, the specified Ubuntu packages, hash-checked release archives, matching prewarmed dependencies and public Mathlib and Physlib caches. The recipe's verification steps succeeded, including a final no-build check covering 9,804 targets.

| Component | Verified version or pin |
|---|---|
| Lean | 4.35.0, `eb6cafb7290e8bd5f2937522d8d804f58f02bafc` |
| Elan, Python and Bubblewrap | 4.2.4, 3.12.3 and 0.9.0 |
| [Physlib](https://github.com/leanprover-community/physlib/tree/4a0b4acf65e13854b5c99a167749d295f849c958) | `4a0b4acf65e13854b5c99a167749d295f849c958`. The build disables artifact relinking as prescribed. |
| [Mathlib](https://github.com/leanprover-community/mathlib4/tree/56a005855ea17e0b0958f73ec801ae140b0a1679) | `56a005855ea17e0b0958f73ec801ae140b0a1679` |
| [RSI-Harness Judge utilities](https://github.com/OpenRSI-Foundation/openphysics-bench/tree/9a842eb4f16b91a69af855ba56f23c50eaad7a2e/RSI-Harness/src/rsi_harness/judge_agent) | `9a842eb4f16b91a69af855ba56f23c50eaad7a2e`. Public harness version chosen for the local Judge simulation. The supplied task does not pin an external hosted harness version. |

The local verifier environments had eight-CPU affinity apiece, isolated process and network namespaces, a read-only toolchain and separate temporary directories. The ordinary adapter probe confirmed nested Bubblewrap. For the wrapper and the long diagnostic the official adapter used the two read-only RSI-Harness modules at `/opt/rsi-isolate`. Its probe selected Landlock ABI 4 with no fallback. The persistent diagnostic also had a verified cgroup limit of 32 GiB. The other runs did not enforce the hosted memory budget. Disk quotas were not independently enforced. Wall-clock times reflect a shared host. Some early experiments overlapped. The successful verification ran as the sole PC-1130 checker after the other attempts had ended. This is a local reproduction, with neither a Docker image identity claim nor a hosted Harbor run.

Follow the [reconstruction and standalone commands](README.md) with your own authorized copy. For the wrapper, provide the Judge mounts described there. For the long diagnostic use those same mounts and run `LEAN_CHECK_TIMEOUT=86400 python3 -I /tests/verifier/check.py /workspace/submission` directly. Preserve the complete separate stdout and stderr for each invocation. Changing an outer limit or skipping the build would produce a different experiment.

## Independent proof evidence

The prior [Lean 4.35 comparison](https://github.com/lzh210/fermionic-stability/blob/d5998bff926a5b1699957d0890698728ab9c7822/pc1130/standalone.txt) elaborated the single source and compared separately generated exports. The unresolved control was rejected and the proof replay passed. The earlier elaboration alone took 32 min 19 s. The [Lean 4.24 journal comparison](https://github.com/lzh210/fermionic-stability/blob/d5998bff926a5b1699957d0890698728ab9c7822/pc1130/journal.txt) additionally treats the position-space model, with a 60,091-declaration Nanoda check. Neither record supplies a JSON verdict from the registered Python entry point.

Earlier exploratory launches used an incomplete local reconstruction with a different Physlib commit. Three ended with setup errors and two were interrupted before they produced results. They are excluded from the pinned experiments above.
