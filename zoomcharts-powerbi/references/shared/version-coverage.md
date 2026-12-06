# Visual-version coverage

Run `python -B <skill>/scripts/validate-filter-visuals.py <report.Report>` during
saved-file validation. Monthly visual releases do not automatically invalidate
older metadata: continue checks of familiar settings. Do not remove an unfamiliar
setting or replace a visual simply to make an older reference pass.

The JSON output includes `versionCoverage` for every recognized Filter instance:
the snapshot's `sourcePackageVersion`, parsed saved `license.lastVersionUsed`
markers, their comparison status and `runtimeVersionVerified: false`. A saved
marker records past use, not the current runtime binary. Missing, malformed,
expression-driven or conflicting markers cannot establish a matching version.
Selectors on individual data points are not visual-wide version evidence.

| Evidence and settings | Result |
| --- | --- |
| Snapshot matches one resolved saved marker | Check covered metadata normally; runtime behavior remains unverified. |
| Different, missing or uncertain saved version; familiar settings pass | Warning with reference and saved versions; continue available checks. A version difference alone is not a failure or an incomplete check. |
| Unfamiliar property or role, even with a matching saved marker | Mark that check incomplete; the reference does not cover it and the marker does not prove the running version. Retain it and verify current metadata. |
| A covered type, enum or binding requirement conflicts without matching version evidence | Mark that check incomplete; confirm matching metadata before changing it. |
| Unknown formatting group | Incomplete: that group is outside supplied coverage. |
| Confirmed covered conflict with matching saved-version metadata | Error against that reference; confirm current runtime evidence before a version-sensitive correction. |
| Independent structural defect, such as missing field/query reference or out-of-page bounds | Error regardless of version difference. |

For example, an older reference may know a chart's label color but not a new
label-background setting. It can check the familiar color, report that the
background setting is not covered, and avoid declaring the new feature invalid.
A familiar setting's changed enum can also be version-dependent; without matching
evidence it stays incomplete rather than being automatically rewritten.

Supply a verified matching metadata snapshot with `--metadata <slug>=<snapshot.json>`
when available. Match exact product, Filter variant and version; do not relabel an
older snapshot or saved marker to silence a notice. Exact-version supplements
extend only their evidenced formatting groups and never make the entire base
snapshot current. They are reported separately in `schemaExtensionsUsed`.

Read `status`, `findings` and `versionCoverage` together. Exit 0 includes clean
results and notices, exit 1 denotes errors, and exit 2 denotes incomplete coverage
or invalid inputs. A successful static check means only the reported reference
checks passed. Independently validate model semantics, saved appearance and
authorized interactions through the supported Power BI workflow. Mention version
limitations to the user when they affect confidence or an intended feature.

Update bundled metadata when new features need support or existing behavior
changes; a calendar month alone requires no skill update. Assess a release by
running matching, differing and unknown-marker cases, unfamiliar properties and
roles, changed enums, and independent structural failures. A reference-only case
must keep familiar checks useful while exposing its actual gaps. These checks
are shipped in the validator; maintenance fixtures do not substitute for them.
