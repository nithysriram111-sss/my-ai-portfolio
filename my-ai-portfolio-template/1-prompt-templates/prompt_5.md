# Prompt 05: AI Report Accuracy and Validation

**Task:** Verify that an AI-generated air quality report is consistent with the actual dataset and calculated AQI category.

## Weak prompt (before)

```text
Check whether this air quality report is correct.
```

## Improved prompt (after)

```text
ROLE:
Act as an AI output quality reviewer and environmental data analyst.

TASK:
Review an AI-generated weekly air quality report and check whether its statements agree with the supplied dataset and calculated results.

CONTEXT:
The report is generated from daily city air quality readings containing PM2.5, PM10, NO2 and AQI values.

INSTRUCTIONS / CONSTRAINTS:
1. Compare the reported average AQI with the value calculated from the dataset.
2. Verify that the AQI category matches the supplied official category.
3. Check whether the reported best and worst days are correct.
4. Check whether all pollution measurements are supported by the dataset.
5. Identify unsupported statements, incorrect values and missing information.
6. Never invent or modify dataset values.
7. Clearly identify any mismatch.
8. Do not approve a report if its AQI category does not match the calculated category.

FORMAT / AUDIENCE / TONE:
Present the results under:
- Accuracy Check
- Errors Identified
- Required Corrections
- Final Validation Status

Use simple, clear English.
```

## Scores (1 to 5)

| Tool | Version | Relevance | Format | Tone | Accuracy |
|---|---|---|---|---|---|
| ChatGPT | before | Pending | Pending | Pending | Pending |
| ChatGPT | after | Pending | Pending | Pending | Pending |
| Gemini | before | Pending | Pending | Pending | Pending |
| Gemini | after | Pending | Pending | Pending | Pending |
| Claude | before | Pending | Pending | Pending | Pending |
| Claude | after | Pending | Pending | Pending | Pending |
| Copilot | before | Pending | Pending | Pending | Pending |
| Copilot | after | Pending | Pending | Pending | Pending |

## Failure observed

The weak prompt does not specify which values must be checked or how errors should be reported. It may produce a general opinion without verifying the actual data.

**Testing status:** Pending actual testing.

## Change made

Added specific validation criteria, AQI category verification, error identification and a structured output format.

## Result after change

Pending actual testing and comparison.

## Honest conclusion

A detailed validation prompt helps identify inconsistencies in AI-generated reports. Final numerical accuracy must be verified using Python and Pandas rather than relying only on AI.


