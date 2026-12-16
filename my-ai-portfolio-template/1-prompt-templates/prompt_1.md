# Prompt 01: AI-Based City Air Quality Report Generation

**Task:** Generate a weekly air quality report using uploaded city air quality data. The report should explain pollution levels, identify the best and worst days, and provide precautions for citizens.

## Weak prompt (before)

```text
Generate an air quality report for Chennai.
```

## Improved prompt (after)

```text
ROLE:
Act as an environmental data analyst and AI report writer.

TASK:
Generate a weekly city air quality report using the supplied air quality dataset.

CONTEXT:
The dataset contains date, city, PM2.5, PM10, NO2 and AQI readings.
The report is intended for public awareness.

INSTRUCTIONS / CONSTRAINTS:
1. Use only the supplied dataset.
2. Explain the weekly average AQI.
3. Identify the best and worst air quality days.
4. Include PM2.5, PM10 and NO2 information.
5. Use the AQI category calculated and supplied by Python.
6. Do not invent or modify numerical values.
7. Mention missing data if any.
8. Provide exactly three practical precautions for citizens.
9. Do not provide unsupported health claims.

FORMAT / AUDIENCE / TONE:
Write approximately 150 words.
Use simple, citizen-friendly English.
Organize the response with a title, weekly summary,
pollution observations and three precautions.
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

The weak prompt does not specify the dataset, report structure, required calculations, word limit or output requirements. This may result in a general response that does not adequately address the actual air quality readings.

**Testing status:** Actual AI outputs and failures are yet to be recorded.

## Change made

The weak prompt was improved by adding a clear AI role, task, dataset context, detailed instructions, numerical accuracy requirements and a defined output format.

## Result after change

Pending actual testing. Compare the weak and improved prompts using the same dataset and record the observed result.

## Honest conclusion

A structured prompt provides clearer instructions and helps guide AI towards a relevant, organized and accurate air quality report. The effectiveness of the improved prompt must be confirmed through actual testing and comparison of AI responses.
