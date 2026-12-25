# cron_registry — vixhal-lane

| job | id | schedule | mode | what |
|---|---|---|---|---|
| zenodo-baraiya-watch | 189146c6e2b1 | every Monday 09:00 PT | no_agent (script-only) | Zenodo query `"Baraiya, Vishal Singh"` (size 25); state `hermes/state/zenodo_baraiya_seen.json` seeded 2026-12-24 with {24534221, 24560046, 24577549}; prints `NEW <id> | <date> | <title>` only on new records; empty stdout = silent. Fire-test PASS. Also watches comment count on `vixhal-baraiya/null-clock-obstruction` issue #1 (state `vixhal_issue1_comments.txt`, seeded 0); prints `NEW-REPLY …` on increase. Fire-test PASS 2026-12-25. |

Script: `C:\Users\akbon\AppData\Local\hermes\scripts\zenodo-baraiya-watch.sh`
Note: Zenodo REST rejects size>25 on this index (HTTP 400); quoted-name full-text query is
the only one that disambiguates him from unrelated "Baraiya" homonyms. His deposits use
creator string "Baraiya, Vishal Singh".
