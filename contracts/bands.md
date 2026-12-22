Freeze the evidence-backed integers first. For each complete scorecard run `python3 scripts/score_band.py <reviewer> <scores...>` from the Skill folder, using the lowercase specialist name and native order. Product Judgement runs it separately for each specialist and device. For a consequential Focal comprehension failure add `--comprehension-failed`. Use the returned band verbatim. Sum the scores and divide by the number of criteria for the average. Recalculate after any change. Incomplete or single-play reviews omit all three.

If execution or the script is unavailable, including in a Markdown bundle, stop at the **first matching** row. Use the exact average and round only its display to one decimal.

| Band | Rule |
|---|---|
| **Broken** | Any score is 0 or the average is at most 1.5. |
| **Significant rework** | Any score is 1 or 2. |
| **Solid** | Every score is at least 3 and the average is below 3.5. |
| **Excellent** | Every score is at least 3 and the average is at least 3.5. |

Check Broken first even without a zero. Totals of at most 4/12 or 6/16 qualify. A consequential comprehension failure caps Focal at Solid. Report only the final band.
