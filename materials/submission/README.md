# Private input required

This directory contains the review instructions only. **Do not give this directory to the checker.** The verifier reads a different, privately generated directory containing exactly one file, `Solution.lean` (1,012,974 bytes).

From the parent directory, follow [the preparation instructions](../README.md). The expected SHA-256 of the generated file is

```text
21583f35d0c86178ddbbb7d522e8763228d0998e155d1d393f12283032a4f0ba
```

The generated file includes the gated problem definitions and the exact target signature. Redistributing that file would reproduce part of the [dataset](https://huggingface.co/datasets/OpenPhysics-Bench/physics-commons-tasks). Keep the authorized input, generated file, working directory, logs containing restricted material and all exports private.

OpenRSI-Physics approved private reconstruction for PC-1130. Reviewers supply their own authorized `Challenge.lean` and use the [pinned generator](https://github.com/lzh210/fermionic-stability/blob/d5998bff926a5b1699957d0890698728ab9c7822/pc1130/prepare.py) at commit `d5998bff926a5b1699957d0890698728ab9c7822`. The wrapper checks the input and output hashes and works with just that one authorized file. A full task tree is required to run the registered checker.

A digest mismatch stops the procedure. Keep the dataset notice intact and resolve any mismatch before verification. Only the one-file private directory goes to the checker. The team has agreed to a 12-hour independent run. The result is pending.
