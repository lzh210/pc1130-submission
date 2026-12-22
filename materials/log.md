# Work log through v1.0.0

The [research record](trace/README.md) documents the development of the stability proof through the release of v1.0.0. Event and call numbers refer to the numeric suffixes of the corresponding identifiers. Dates below use Beijing time (UTC+8). The JSONL files retain their original UTC timestamps. The calculations include preliminary estimates and unsuccessful approaches. The final inequality relies on the rigorous certificate.

| Beijing time | Activity and evidence |
|---|---|
| 16 Dec 2026, 22:16–22:36 | Searched the stability literature and isolated the disjoint exchange. Tested a hyperbolic radial change of variables and estimated the tails of the resulting integral. The first provisional upper bound was 0.897966 for a chosen cutoff of 0.9216. See call 4 and events 68 and 236. |
| 16 Dec, 22:44–23:20 | Studied the unstable side using a trimer with a spectator. Increasing a trial basis from 65 to 129 functions changed the sign found at mass ratio 13.62. This demonstrated why a positive finite-basis minimum cannot settle stability. The trial and analytic mass test are distinct. See events 300, 366, 453 and 713. |
| 16 Dec, 23:40 to 17 Dec, 01:32 | Checked special functions and refined numerical tests. Tested the certificate verifier against changed input. Compiling the growing Lean proof uncovered errors including an application mismatch in call 631. See events 857, 1,110, 1,934 and 2,073. |
| 17 Dec, 04:25–04:51 | Replaced exploratory floating-point bounds by integer checks on fourth-order polynomial data. Controlled the end of the rectangle separately by slopes. See events 5,084, 5,184 and 5,485. |
| 17 Dec, 04:57–05:19 | Compared kinetic and exchange terms with Moser and Seiringer, audited axioms and established the domain and closure arguments including critical masses. See events 5,584, 5,689, 5,807 and 5,990. |
| 17 Dec, by 15:04 | Rebuilt from archives, compared separately exported specifications and proofs, replayed declarations and checked tensor and position-space conventions. See the [release sources](https://github.com/lzh210/fermionic-stability/tree/491af594b721ffba63fe45f33a5d164229caa956) and the summary at event 14,679. |
| 17 Dec, 15:13–19:38 | Reproduced Bo Chen's rational certificate and compared it with the all-sector result. See [prior work](PRIOR_WORK.md) and the [independent repository checks](https://github.com/lzh210/fermionic-stability/actions/runs/49998863745). |
| 17 Dec, 19:37:42–19:38:16 | GitHub published [v1.0.0](https://github.com/lzh210/fermionic-stability/releases/tag/v1.0.0). Events 15,209 and 15,217–15,218 record the release and checksum checks. |

The [verification report](VERIFICATION.md) documents the registered checker run on the input assembled from v1.1.1.
