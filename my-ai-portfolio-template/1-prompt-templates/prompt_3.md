# Prompt 03: Comparative Analysis of City Air Quality

**Task:** Compare the air quality of two cities using the supplied dataset and identify which city has better air quality.

## Weak prompt (before)

```text
Compare the air quality of Chennai and Delhi.
```

## Improved prompt (after)

```text
ROLE:
Act as an environmental data analyst.

TASK:
Compare the weekly air quality of Chennai and Delhi using the supplied CSV dataset.

CONTEXT:
The dataset contains daily readings of PM2.5, PM10, NO2 and AQI for different cities.

INSTRUCTIONS / CONSTRAINTS:
1. Use data from the same selected week for both cities.
2. Calculate the average AQI for each city.
3. Compare average PM2.5, PM10 and NO2 levels.
4. Identify which city has better air quality based on the supplied readings.
5. Explain the differences using numerical evidence.
6. Do not invent or assume missing values.
7. If data is unavailable for a city, clearly mention it.
8. Do not use information outside the supplied dataset.

FORMAT / AUDIENCE / TONE:
Present the comparison in a table.
Give a short conclusion.
Use simple, clear English suitable for a B.Tech student.
```

## Scores (1 to 5)

| Tool | Version | Relevance | Format | Tone | Accuracy |
|------|---------|-----------|--------|------|----------|
| ChatGPT | before | Pending | Pending | Pending | Pending |
| ChatGPT | after | Pending | Pending | Pending | Pending |
| Gemini | before | Pending | Pending | Pending | Pending |
| Gemini | after | Pending | Pending | Pending | Pending |
| Claude | before | Pending | Pending | Pending | Pending |
| Claude | after | Pending | Pending | Pending | Pending |
| Copilot | before | Pending | Pending | Pending | Pending |
| Copilot | after | Pending | Pending | Pending | Pending |

## Failure observed

The weak prompt does not specify the comparison period, required parameters or expected output. The AI may provide a general comparison instead of analysing the supplied dataset.

**Testing status:** Actual AI outputs and failures are yet to be recorded.

## Change made

Added a clear role, comparison period, required measurements, data restrictions and table-based output format.

## Result after change

Pending actual testing and comparison.

## Honest conclusion

A structured prompt can guide AI to compare two cities using relevant numerical evidence. The reliability of the result must be checked against the original dataset.


