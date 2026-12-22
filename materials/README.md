# PC-1130 · Stability of the 2+2 Fermi mixture throughout the closed trimer window

**Zih-Heng Liang and Yiheng Fan, Peking University**

We prove that the PC-1130 charge form is nonnegative throughout the closed trimer stability window, including both critical mass ratios. The proof applies to all admissible charges, with no parity restriction.

## Guide for reviewers

- **Proof development.** The [research record](trace/README.md) follows the literature search, numerical experiments, proof attempts and Lean checks through the [v1.0.0 release](https://github.com/lzh210/fermionic-stability/releases/tag/v1.0.0) on 17 December 2026. The [work log](log.md) identifies the main steps and the [format notes](trace/REDACTION.md) explain the redactions.
- **Registered statement.** Version v1.1.1 connects the proof to the PC-1130 target. Reviewers can [reconstruct the checker input](submission/README.md) using their own authorized `Challenge.lean`, as agreed with OpenRSI-Physics. Use proof commit `d5998bff926a5b1699957d0890698728ab9c7822`. The resulting `Solution.lean` must have SHA-256 `21583f35d0c86178ddbbb7d522e8763228d0998e155d1d393f12283032a4f0ba`.
- **Local verification.** The unmodified registered checker [accepted the target](check_output.txt) in 21,031 seconds with `LEAN_CHECK_TIMEOUT=86400` (`valid=true`, level `A`, milestone `L4`, score `1`). The [1,800-second default run](check_output.default-1800.txt) and [420-second wrapper](check_output.wrapper-420.txt) timed out. See the [verification record](VERIFICATION.md) for details.
- **Independent review.** OpenRSI-Physics has agreed to rerun the unmodified checker with a 12-hour budget. Both the official verdict and the contribution grade are pending.

[record.json](record.json) lists the proof version, input digest and verification results. To check the published files from this directory, run `python3 -I trace/verify.py` and `sha256sum -c SHA256SUMS`.

## Claim and scope

For a relative mass $m>0$, put $R=\max(m,1/m)$. The [released proof](https://github.com/lzh210/fermionic-stability/tree/d5998bff926a5b1699957d0890698728ab9c7822) gives the exact threshold
$$
R\le \alpha_*=\frac{a_*}{1-a_*},\qquad
\frac{2}{\pi a_*^2}\left(\frac{a_*}{\sqrt{1-a_*^2}}-\arcsin a_*\right)=1,\quad 0<a_*<1.
$$
Here $a_*$ is unique. The numerical enclosure $13.6069656978993<\alpha_*<13.6069656978995$ is for orientation. All inequalities use the exact root. For every mass in the closed window, including both critical masses, every admissible charge at every positive shift has nonnegative charge form.

The [manuscript](https://github.com/lzh210/fermionic-stability/blob/d5998bff926a5b1699957d0890698728ab9c7822/output/pdf/cartesian.pdf) controls the single exchanges on the range of the disjoint exchange. Keeping the cross term between the two momentum evaluations reduces the needed estimate to two bounds on integrals over a rectangle. Integer arithmetic certifies the estimates, with a separate bound near the endpoint. The argument applies to all angular momenta and both reflection sectors.

## Scope of the Lean proofs

Fix positive $m$ and shift $\mu$. Write $W$ for the two subsystem tests, $P$ for nonnegativity on *all* admissible charges and $B_0$ for a lower bound on the unit sphere of the specified Moser–Seiringer position-space form at zero coupling.

| Statement | Evidence |
|---|---|
| $W\iff R\le\alpha_*$ | `PC1130Proof.window_iff` uses the critical function and its monotonicity at reciprocal masses. |
| $W\Rightarrow P$ | The PC-1130 target, quantified over charges. [Standalone.lean.inc](https://github.com/lzh210/fermionic-stability/blob/d5998bff926a5b1699957d0890698728ab9c7822/pc1130/Standalone.lean.inc) invokes the sufficient direction of `Stability.sharp_charge_iff`. |
| $P\iff B_0$ | The separate [position-space comparison](https://github.com/lzh210/fermionic-stability/blob/d5998bff926a5b1699957d0890698728ab9c7822/pc1130/Journal.lean.inc) proves `all_charges_iff_journal` for the specified transforms. The lower bound excludes negative charge directions by collapse. Nonnegativity gives a lower bound via the shifted identity. |
| $P\Rightarrow W$ | Requires additional results. `all_charges_iff_window` uses the sharp journal theorem. This does not follow merely by reversing the submitted implication. |

The [common bridge](https://github.com/lzh210/fermionic-stability/blob/d5998bff926a5b1699957d0890698728ab9c7822/pc1130/Bridge.lean.in) passes to measurable representatives up to almost-everywhere equality and transports exceptional sets through the momentum evaluations. It identifies the charge form with the laboratory expression times $2\pi^2 m/(1+m)>0$. The position-space comparison also checks integrability of the diagonal and combined exchange densities. Thus the comparison does not rely on an integral convention for divergent expressions. The broader finite-coupling, collapse and closure results have their own proofs in the paper. The submitted implication alone does not establish those claims.

## Reproduce the input privately

Use Linux x86-64, Python 3.10 or newer, Git, GNU patch and the GNU core utilities. Obtain your own authorized task from [OpenPhysics-Bench](https://huggingface.co/datasets/OpenPhysics-Bench/physics-commons-tasks) at revision `c8eaa2a1b604f4106a012d66f660644cbb6a8568`. Set `CHALLENGE` to the absolute path of your authorized `Challenge.lean` and start in the directory containing this README. For a complete task tree set `TASK` to the path of `tasks/PC-001130` and `CHALLENGE="$TASK/tests/verifier/lean/Challenge.lean"`. The helper also accepts `"$TASK"` in place of `"$CHALLENGE"` to compare both task copies. Keep the protected files outside any public checkout.

```bash
set -euo pipefail
umask 077
here="$PWD"
work=$(mktemp -d)
pin=d5998bff926a5b1699957d0890698728ab9c7822
git clone --quiet --branch v1.1.1 --depth 1 https://github.com/lzh210/fermionic-stability.git "$work/proof"
test "$(git -C "$work/proof" rev-parse HEAD)" = "$pin"
python3 -I "$here/prepare_submission.py" "$work/proof" "$CHALLENGE" "$work/private"
sub="$work/private/submission"
test "$(stat -c %s "$sub/Solution.lean")" = 1012974
sha256sum "$sub/Solution.lean"
```

The sole file in `$sub` must have SHA-256 `21583f35d0c86178ddbbb7d522e8763228d0998e155d1d393f12283032a4f0ba`. The helper verifies the release manifest, input digest and output digest. The pinned generator checks the definition block and target signature. It flattens the 206 project modules in the dependency closure and adds the bridge. It does not fetch any problem files. The reference `Challenge.lean` has SHA-256 `4229da59f931f954e1d5a37b3cbd7eab5cbbbc62fa3f06df592639f81769d909`. The wrapper calls `python3 -I "$work/proof/pc1130/prepare.py" standalone "$CHALLENGE" "$work/private/assembly"` and stages only the generated source. See [submission/README.md](submission/README.md) for the access constraint.

## Run the registered local verifier

The remaining steps require the complete authorized task tree in `$TASK`. The task specifies a Linux amd64 environment with 8 CPUs, 32,768 MB memory, 20,480 MB storage and no GPU. Build on a private local engine, with a local context and no remote cache or upload. The build requires network access to public dependencies. Run verification with networking disabled and a read-only toolchain. This is a reference Docker invocation for a local engine. The [run record](VERIFICATION.md) describes the rootless build and commands actually used here.

```bash
docker build --platform linux/amd64 --tag pc1130-local:c8eaa2a "$TASK/environment"
run_pc1130_local() {
  docker run --rm --platform linux/amd64 --cpus 8 --memory 32g --network none \
    --read-only --tmpfs /tmp --tmpfs /scratch --tmpfs /run/user \
    --ulimit stack=536870912:536870912 --env TMPDIR=/scratch \
    --mount "type=bind,src=$TASK/tests,dst=/inputs,readonly" \
    --mount "type=bind,src=$sub,dst=/workspace/submission,readonly" \
    --workdir /inputs "$@" pc1130-local:c8eaa2a \
    python3 -I verifier/check.py /workspace/submission
}
run_pc1130_local >"$work/check_output.default-1800.txt" 2>"$work/check_stderr.default-1800.txt"
tail -n 1 "$work/check_output.default-1800.txt" | python3 -I -m json.tool
```

Read the last JSON line even if the process exits successfully. Inspect `valid`, `score`, `milestone` and the message. A JSON verdict with `valid=false` and a timeout message gives no mathematical counterexample. A wrapper timeout may instead produce no JSON at all. Never substitute the output of a different mode. For a diagnostic with ordinary Bubblewrap use `run_pc1130_local --env LEAN_CHECK_TIMEOUT=86400` and a separate output file. See the [run record](VERIFICATION.md) for the successful command under the RSI adapter. The packaged harness has its own outer deadline.

The task's sandbox adapter distinguishes the standalone procedure from a platform Judge. An ordinary Docker container may lack nested namespace support. If it reports unconfined execution, stop and use a host with working nested Bubblewrap or the official isolation harness before checking untrusted code. For the packaged procedure the Judge mounts the supplied tests, a fresh verifier log directory and the RSI-Harness isolation programs, then runs `/bin/bash /tests/test.sh`. Merely mounting a directory at `/tests` does not provide this environment.

### Reproduce the successful extended mode

This mode uses the registered Python program with its timeout variable and the official RSI isolation adapter. Keep both the default result and the 420-second test result separate. Inside a private local Judge environment with the inputs mounted as above, `/opt/rsi-isolate` must contain the [pinned official files](https://github.com/OpenRSI-Foundation/openphysics-bench/tree/9a842eb4f16b91a69af855ba56f23c50eaad7a2e/RSI-Harness/src/rsi_harness/judge_agent). Check those modules before use. Set the affinity to eight available CPUs, use a private network namespace with no external network and give the checker a fresh writable temporary directory. We used a non-root user and a read-only `/opt/lean-env`. The 86,400-second ceiling below reproduces the local experiment. The team will apply its own 43,200-second verification budget. The inspection command below must report a working isolation mode. Our run selected Landlock.

```bash
set -euo pipefail
umask 077
cd /opt/rsi-isolate
printf '%s  %s\n' \
  142dfd13688087f83323ed8108ce1afa49305a4561b3467660bfc6e6e8b09f76 rsi_isolate.py \
  6ddd71e0fc01e53e359819d158ed8e6c32dd91abf5d1db070aab1e6b7ea0b704 judge_isolation.py | sha256sum -c -
cd /workspace
python3 -I -S -B /opt/rsi-isolate/rsi_isolate.py isolation
python3 -I -S -B /opt/rsi-isolate/rsi_isolate.py run --no-network -- /usr/bin/true
ulimit -s 524288
LEAN_CHECK_TIMEOUT=86400 python3 -I /tests/verifier/check.py /workspace/submission \
  > /logs/verifier/check_output.txt 2> /logs/verifier/check_stderr.txt
tail -n 1 /logs/verifier/check_output.txt | python3 -I -m json.tool
```

Retain the two output files outside the container. Our launcher collected stdout and stderr on the host and verified that the sandbox fault record was empty. The reported elapsed time varies by host. In particular, the exact output digest need not repeat when the printed time changes. The file and export digests, the accepted target and the verdict fields are the substantive checks.

For independent comparison of already elaborated exports, the [Lean 4.35 instructions](https://github.com/lzh210/fermionic-stability/tree/d5998bff926a5b1699957d0890698728ab9c7822/pc1130) include a negative control. The Lean 4.24 section there covers the separate position-space comparison. Neither procedure replaces the registered run.

## Sources and records

Please credit OpenRSI-Physics, [Physics Commons, PC-1130](https://openrsi.foundation/openrsi-physics/#commons/p/PC-1130) (2026), [Endo and Castin](https://arxiv.org/abs/1507.05580), [Moser and Seiringer](https://research-explorer.ista.ac.at/download/154/5729) and [Castin](https://doi.org/10.5802/crphys.244). See [prior submissions and literature](PRIOR_WORK.md), the [work log](log.md), the [redacted trajectory](trace/README.md) and the [release bibliography](https://github.com/lzh210/fermionic-stability/blob/d5998bff926a5b1699957d0890698728ab9c7822/paper/cartesian_bibliography.tex). Substantial AI assistance contributed to the research, Lean formalization, computations and writing.

Respect the [dataset terms](https://huggingface.co/datasets/OpenPhysics-Bench/physics-commons-tasks). Keep the canary intact on local copies. Do not redistribute the data or use the covered problems, solutions or trajectories for training or fine-tuning. No license on the public repository overrides those conditions.
