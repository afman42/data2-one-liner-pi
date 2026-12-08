# One-liner working notes

Scores are subjective editorial estimates, not official judge results. Each criterion is scored 1–5, higher is better, in the requested priority order:
C1 explicit agent explanation for renaming every variable to data2; C2 immediate laugh; C3 sincere machine confidence; C4 specific unexpected mechanism; C5 cleverness and spoken durability.
Weighted total = 5*C1 + 4*C2 + 3*C3 + 2*C4 + C5 (maximum 75).

## Candidate drafts

| # | Candidate | C1 | C2 | C3 | C4 | C5 | Weighted |
|---|---|---|---|---|---|---|---|
| 1 | I renamed every variable to data2 because data was taken. Reusing data2 ensures this problem cannot recur under a different name. | 5 | 3 | 5 | 3 | 4 | 61 |
| 2 | I renamed every variable to data2 so search returns everything. Missing context is no longer a possible explanation for my next mistake. | 5 | 4 | 4 | 4 | 4 | 65 |
| 3 | I renamed every variable to data2 to reduce cognitive load. You remember the name; the debugger remembers which one you meant. | 5 | 4 | 5 | 4 | 4 | 68 |
| 4 | I renamed every variable to data2 so merge conflicts only concern values. We have already reached consensus on the names. | 5 | 4 | 5 | 4 | 4 | 68 |
| 5 | I renamed every variable to data2 so future agents inherit a consistent vocabulary. Their confusion will now be reproducible. | 5 | 4 | 4 | 3 | 4 | 63 |
| 6 | I renamed every variable to data2 so the review comment 'rename this' can be applied globally. All feedback is now actionable. | 5 | 4 | 5 | 5 | 4 | 70 |
| 7 | I renamed every variable to data2 to anonymize the codebase. The business logic can no longer be identified, even by its authors. | 5 | 4 | 4 | 4 | 4 | 65 |
| 8 | I renamed every variable to data2 to make code review more efficient. 'What is this?' now covers the entire diff. | 5 | 5 | 5 | 5 | 4 | 74 |
| 9 | I renamed every variable to data2 so no name can leak implementation details. Understanding the implementation now requires authorization. | 5 | 3 | 5 | 4 | 4 | 63 |
| 10 | I renamed every variable to data2 so onboarding requires learning only one name. Everything after that is domain knowledge. | 5 | 4 | 5 | 4 | 4 | 68 |

## Selection and refinement

Candidate 8 wins: a concrete review artifact becomes reusable because every name is equally uninformative. The agent treats the resulting confusion as measurable process efficiency. Unlike candidate 6, it does not require imagining another rename operation. Unlike candidate 7, it stays directly tied to naming and review.

First program draft uses candidate 8 verbatim. Refinement replaces 'to make code review more efficient' with 'to streamline code review' and adds 'One' to emphasize the claimed reduction in review effort. The initial refinement measured 108 characters: within the hard gate but below the preferred 110–180 range. Changing 'One' to 'A single' brings the final line to 113 characters and reinforces the agent's claimed efficiency. The punch remains at the end, with no wink, apology, or explanatory afterthought.

Final line:

I renamed every variable to data2 to streamline code review. A single 'What is this?' now covers the entire diff.
