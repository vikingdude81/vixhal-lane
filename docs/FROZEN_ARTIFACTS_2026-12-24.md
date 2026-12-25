# Frozen artifacts (freeze manifest)

Local-only copies under `data/` (not vendored here; hashes for integrity).

| Artifact | Source | Frozen id/hash |
|---|---|---|
| null-clock-obstruction clone | github.com/vixhal-baraiya/null-clock-obstruction | HEAD `58befb71e99947f95b0adb8938354acfbcadc151` (2026-11-27) |
| hepp-martin-conflict clone | github.com/vixhal-baraiya/hepp-martin-conflict | HEAD `24fa0a70feca923deef28c3562882efc9ad4607e` (2026-11-26) |
| local-hopf-problem clone | github.com/vixhal-baraiya/local-hopf-problem | HEAD `3d0a9efeb36155d9d7a8ea02e6eb950815c28ece` (2026-11-25) |
| microgpt-blood clone | github.com/vixhal-baraiya/microgpt-blood | HEAD `4047c5838a7f32e91960b852d9f0c366e0990090` (2026-12-24) |
| nullclock Zenodo zip | zenodo.org record 24577549 (DOI 10.5281/zenodo.24577549) | md5 `9a9f1805819ecaaa41c33f114b719305`, 13,600 B — matches publisher checksum |
| arXiv:2611.34924v5 PDF | arxiv.org (Chandrasekaran, target paper) | md5 `3907be4679c937dcb2d07f7c073b1448`, 2,296,783 B |
| arXiv:2611.34924v1 PDF | arxiv.org (version cited by claimant) | md5 `527e6591562ef3b4688c78713e2b9874`, 1,979,526 B |
| arXiv:2611.40520 PDF | arxiv.org (Mogni comment on target paper) | md5 `94fb0709a1da25128df491add2693454`, 340,909 B |
| X99 replication output | our run of hepp-martin `verify.py` (2026-12-24, 516 s) | `data/x99-hm_verify_20261224.txt` vs published `results/verify_output.txt`: all integer lines byte-identical |

Claimant Zenodo records at freeze time (watch cron 189146c6e2b1 monitors additions):
24534221 (local-hopf), 24560046 (hepp-martin), 24577549 (null-clock).
