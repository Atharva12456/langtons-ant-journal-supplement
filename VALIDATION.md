# Verification of this delivery

The journal ZIP combines the existing verification bundle (retained and
replacement period-60 records, exact Java source, checks and Lean project)
with the openly downloadable v1.0.2 records and cited mathematical
certificates. Archive payloads are preserved independently of the new
documentation. Existing period-60 checks verify hashes of the retained
engines, the published certificate and historical auditor, and retained
shards. The supplied period-58 manifest also matches the actual
`PositiveGrowthResidueSearch.java` SHA-256:
`315c18bd3f7749750fc8c618d5b3f464756d2ddd64bda5dd9be4cbb1f33e9c23`.
Period-50 to -56 summaries identify their shard hashes but do not record
an executable source digest. The separate dated through-48 tarball
preserves its historical engines with its own manifest; do not infer a
single source digest across all dates.

Replayed in a fresh directory with OpenJDK 21.0.13.1 and Python 3.12.16:

- Through-32 baseline and through-48 positive-growth coverage audits.
- Periods 50, 52, 54, 56 and 58: every recorded shard digest, metadata,
  counts and 2,048 prefix ranks per period; zero accepted words.
- Period 60: all 225 replacement records plus audited retained records,
  exact coverage of 2,048 prefix ranks and zero recorded accepted words.
  The regenerated coverage JSON agrees byte for byte with the supplied one.
- Full six-row strip replay and primitive-diagonal symbolic verifier:
  zero symbolic survivors, with the certificate's source hash confirmed.
- All 244 suffix tables and 244 transformed endpoint bitsets, freshly
  compiled from source and checked by the independent forward algorithm.
- Physical chronology comparison for 10,702 short words and 104
  standard-highway phases, freshly compiled from source.
- Fresh replay of the 99 near-empty replacement ranks selected by
  `--quick`: zero hits. The other ranks were not rerun during this check.
- 104-step witness checks against the revised Overleaf source: drift
  (2,-2), growth 12, width 10 and an 11-cell least seed.

The long search trees were not rerun in this validation; the corresponding
coverage and counts refer to archived records. The Lean project and
earlier macOS Lean audit are included as recorded; Lean was not rebuilt
in this validation. See the formalization boundary for its exact scope.
