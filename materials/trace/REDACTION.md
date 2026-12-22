# Research record and redactions

The four JSONL files document how the proof developed, from the initial research question to the checks on the [v1.0.0 release](https://github.com/lzh210/fermionic-stability/releases/tag/v1.0.0). The 15,220 events retain their order and original UTC timestamps.

| Milestone | UTC | Beijing (UTC+8) |
|---|---|---|
| Research begins | 2026-12-16 14:16:30.228 | 2026-12-16 22:16:30.228 |
| GitHub publishes v1.0.0 | 2026-12-17 11:37:42 | 2026-12-17 19:37:42 |
| End of the release record | 2026-12-17 11:38:16.241 | 2026-12-17 19:38:16.241 |

## Reading the record

Identifiers link 4,373 tool calls to 4,408 output batches. The 5,538 command records include 586 failures. The [work log](../log.md) points to intermediate estimates, revisions and specific checks.

Placeholders mark private information and third-party passages in commands, tool outputs and embedded records. Search terms, source references and test results help readers follow the proof. References to external software and papers do not change their original licenses. Numbered aliases for local process and wait handles preserve cross-references within the export. The [event ledger](omissions.tsv) records field-level changes by event ID, including normalization. The [category counts](counts.tsv) summarize those entries. The [media index](media.tsv) links 185 frame references to their status and file metadata. The 167 PNG files match the recorded image bytes.

## Software references

The record includes search matches, declaration names and diagnostic messages from Lean and its dependencies. The respective projects and contributors retain their rights. The source paths in the command records identify the files consulted. For the upstream Apache 2.0 terms, see [Mathlib](https://github.com/leanprover-community/mathlib4/blob/v4.24.0/LICENSE), [Lean](https://github.com/leanprover/lean4/blob/v4.24.0/LICENSE) and [Lean4Lean](https://github.com/digama0/lean4lean/blob/master/LICENSE). The [proof repository’s notice](https://github.com/lzh210/fermionic-stability/blob/d5998bff926a5b1699957d0890698728ab9c7822/NOTICE) credits the upstream authors and describes the compatibility patches. Event 14,419 reproduces the Apache 2.0 license.

## Verification

The [offline check](verify.py) verifies the file hashes, sequence numbers, task boundaries and links between calls, outputs and images. The [trajectory guide](README.md) gives the commands and the SHA-256 of the concatenated stream.

The [verification report](../VERIFICATION.md) describes the PC-1130 checker runs using v1.1.1. The [dataset conditions](https://huggingface.co/datasets/OpenPhysics-Bench/physics-commons-tasks) apply to this material, including the restrictions on training and fine-tuning.
