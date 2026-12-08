# Test Log – AI-16 City Air Quality Report Generator

| No. | Test input / scenario | Expected result | Pass/Fail |
|---:|---|---|---|
| 1 | Load the supplied sample CSV | CSV loads and preview is displayed | Pending |
| 2 | Upload a CSV with all required columns | Data is accepted | Pending |
| 3 | Upload an empty CSV | Clear error is displayed | Pending |
| 4 | Upload CSV missing the `aqi` column | Missing-column error is displayed | Pending |
| 5 | Upload a row with an invalid date | Invalid-date error is displayed | Pending |
| 6 | Upload a row with non-numeric PM2.5 | Numeric-value error is displayed | Pending |
| 7 | Upload AQI value 501 | Out-of-range error is displayed | Pending |
| 8 | Select a week with fewer than seven recorded days | Available days are counted; report states missing days were not measured | Pending |
| 9 | Generate a report with a valid Groq API key | Report and three precautions are displayed | Pending |
| 10 | Simulate an AI category that differs from Pandas | AI output is rejected | Pending |

## Prompt improvement
Initial prompt: ask the model to write the report using the supplied calculated statistics.

Improvement: explicitly require JSON output, require the exact Pandas category, prohibit recalculating values, and require exactly three general precautions.

Re-test result: Fill in after running the application. Do not claim improvement until tested.
