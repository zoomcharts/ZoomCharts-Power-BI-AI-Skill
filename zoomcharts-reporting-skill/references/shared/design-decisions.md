# Design decisions and outcome review

Apply the [enforced planning, composition and delivery contract](enforced-design-contract.md). Generic delegation means applying the skill fully; it does not waive configuration choices or checks. Start analytical pages with five complementary charts, default horizontal bars to at most 30% of page width, and carry applicable outcomes into saved-report review.

Read before proposing a broad layout and when reviewing or correcting one. This
contract applies to the distributed skill without private notes, prior chats or
machine-specific resources. Product guides still determine supported mechanisms;
user selections and task scope remain authoritative.

## Content-sized composition

Allocate width and height independently from displayed information, measured
labels, controls and useful exploration states. For every substantial panel ask:
**Could it be materially smaller while remaining readable and usable, and would
reallocating that space improve the page?** Compare a compact arrangement when
the answer may be yes. Reallocation can improve another visual, introduce a
distinct supported question within scope, or create useful breathing room; it
does not require a replacement chart or maximum density.

For tables, inspect column widths and row capacity separately. Few short columns
do not earn a wide container merely because it aligns with the canvas. Few rows
do not earn a tall container merely because more might appear after drilling.
Check opening and representative expanded states; a purposeful scrollable
viewport can retain access without reserving maximum space in every state.
Long identifiers, many necessary rows, accessibility or interaction requirements
can justify more room when the rendered result demonstrates that need.

Apply the same reasoning to plots, KPIs and surrounding bands. Count actual
marks after grouping and filtering. Do not equate occupied rectangles with
useful information, or turn a sparse chart into oversized marks to fill its box.

## Coverage follows the analytical task

Use the five-complementary-chart starting requirement for pages intended for analysis and
exploration, including pages named detail, regional, product or similar. Count
charts separately from tables, KPIs and controls; several series, drill levels
or parameter states of one chart still count as one chart. Each chart needs a
distinct useful question or an explicit simultaneous-comparison benefit.

Judge exceptions by the task, not the page label. A record-inspection page can
appropriately center on a table. A complex geographic or relationship view,
limited source evidence or an explicit content restriction can justify fewer
charts. Demonstrate the need and preserve scope. Do not add filler, duplicate
questions or force a fixed grid to reach a number. More than five charts also
requires a readability and analytical-value review, not automatic rejection.

## Relationships determine configuration opportunities

Inspect comparisons, contributions, distributions, trends, hierarchies,
associations and geography before choosing the configuration. Evaluate relevant
supported features and their tradeoffs rather than reproducing a default chart.
For comparable actual/reference data, assess the selected product's appropriate
comparison treatments, such as reference segments, markers, bands or overlap,
alongside ordinary series comparisons. Verify exact support and meaning first;
a changing per-member reference is not interchangeable with a constant threshold.

A chart-family request does not settle a treatment. For example, “columns
comparing observed values with a benchmark” leaves the comparison mechanism
open; “side-by-side columns” settles that aspect for the specified visual only.
Likewise, a hierarchy does not settle opening scope, and a style reference does
not select analytical features. Keep an explicit selection scoped to its actual
visual and aspect. Cite the relevant words or conversation reference in the
existing configuration review rather than expanding their meaning.

Offer illustrated alternatives for meaningful unresolved choices under the
existing one-decision workflow. Only explicit configuration-specific delegation permits choosing that scoped
treatment without another options turn; generic design delegation does not. When no meaningful
alternative exists, explain the data/capability reason internally. Detailed
requirements alone are not evidence of no choice. A helper can check that a
record exists; it cannot establish that its source or reasoning is true.

## Reviews must close the failed outcome

Inspect whole pages at their intended viewing size, then affected visuals and
representative child/filtered states. Review information value and proportions
as well as units, text, controls and interactions. An enlarged crop can diagnose
a problem but does not establish whole-page readability.

For each finding retain its stable identity and failed outcome in the task's
existing review notes. Record the correction and fresh evidence of that same
outcome, including the surrounding page. Changing a different property does
not close the finding. A sizing complaint requires a sizing/composition review;
more data rows, different labels or valid JSON alone are not proof of correction.
If the outcome remains failed or cannot be verified, keep that status visible.
Do not silently remove, rename or declare the finding passed.

Reasons explain intent; they do not automatically waive review. A valid
exception must be consistent with user scope, data and rendered evidence.
Preserve warnings and record their disposition rather than adding a reason
string solely to make the helper quiet. A structured declaration is still not
proof of user consent, visual quality or runtime behavior.

## Shipped checks and worked examples

Run the portable helper from the installed or distributed skill:

```text
python -B <skill>/scripts/review-design.py --plan <task-owned>/plan.json
python -B <skill>/scripts/review-design.py --plan <skill>/assets/wireframes/example-design-review.json
```

The self-contained fictional example includes a compact analytical composition,
a sparse table, an insufficient exploratory page and a record-focused exception.
Read the `review_example` explanation on each page. Expected concerns are
intentional: the file teaches how to interpret findings, not how to obtain a
warning-free score. No private workbook or platform-specific path is needed.

The helper flags candidate layout/coverage problems using deliberately broad
heuristics. Area heuristics are diagnostic triggers. The 30% horizontal-bar default and
scoped exception requirements are enforced allocation rules. It also detects candidate paired-series comparisons and missing decision
records. The agent must inspect semantic opportunities that cannot be inferred
from the plan and must visually assess exceptions and corrections.

Optional metadata on the existing plan supports that review:

- `analysis.relationships`: meaningful relationship names, for example
  `comparison`, `contribution`, `distribution`, `trend`, `hierarchy`,
  `association` or `geography`. Do not infer business meaning from field names.
- `configuration_review.comparison_decision`: `treatment`, `basis`
  (`user_selected`, `delegated` or `data_capability`), `scope` and `evidence`.
  The evidence identifies the actual instruction or inspected capability/data
  reason. This records a candidate comparison's resolution; it does not draw it.
- Page `coverage_exception`: `kind` (`records`, `complexity`, `source_limits`
  or `user_scope`, plus `content_readability` for four charts) and `evidence`,
  `outcome_check`; three-chart complexity also needs `central_panel_id` and
  `space_requirement`. See the enforced contract for applicability. The checker retains an exception-review
  warning; a label or reason string alone cannot disable the coverage check.

For machine-readable correction notes, the existing `--acceptance` input accepts
`previous_status: "failed"`. A subsequent `status: "passed"` then needs
`outcome`, `correction`, `prior_evidence`, fresh `evidence` and `page_evidence`.
Use real task-owned evidence references. The helper checks completeness and
that the before/after references differ; it cannot inspect their truth or judge
whether the correction addresses the outcome. Ordinary checks retain their
existing format; no separate questionnaire or approval artifact is required.
