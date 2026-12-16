# Prompt 02: CSV Data Analysis Using Python and Pandas

**Task:** Analyse a city air quality CSV dataset, calculate statistical values, identify missing data and present meaningful results.

## Weak prompt (before)

```text
Analyse this CSV file and give me the results.
```

## Improved prompt (after)

```text
ROLE:
Act as a professional Python data analyst.

TASK:
Analyse the supplied air_quality.csv dataset using Python and Pandas.

CONTEXT:
The dataset contains date, city, PM2.5, PM10, NO2 and AQI columns. It contains daily air quality readings for multiple cities.

INSTRUCTIONS / CONSTRAINTS:
1. Check whether all required columns are available.
2. Identify missing and invalid values.
3. Calculate average PM2.5, PM10, NO2 and AQI.
4. Calculate city-wise average AQI.
5. Identify the city with the highest and lowest average AQI.
6. Do not invent or assume missing values.
7. Explain the results using the actual dataset.
8. Use Python and Pandas for calculations.

FORMAT / AUDIENCE / TONE:
Present the results in clear tables.
Explain important findings in simple English.
Use headings and short explanations suitable for a B.Tech student.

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

The weak prompt does not specify the required columns, calculations, validation steps or expected output format. The response may be too general and may not provide useful statistical analysis.

**Testing status:** Actual AI outputs and failures are yet to be recorded.

## Change made

Added a clear role, dataset context, specific calculations, data validation instructions and a structured output format.

## Result after change

Pending actual testing and comparison.

## Honest conclusion

A detailed prompt helps AI understand the required data analysis task and produces a more organized response. Actual accuracy must be verified against calculations performed using Pandas.
