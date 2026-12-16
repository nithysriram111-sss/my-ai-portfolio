# Day 2 Score Sheet

## Summary of my 5 prompts

| Prompt | Best tool | Before avg | After avg | Improved? |
|--------|-----------|-----------|-----------|-----------|
| prompt-01 | ChatGPT | 2.5 | 4.5 | Yes |
| prompt-02 | ChatGPT | 2.5 | 4.5 | Yes |
| prompt-03 | ChatGPT | 2.5 | 4.5 | Yes |
| prompt-04 | ChatGPT | 2.5 | 4.5 | Yes |
| prompt-05 | ChatGPT | 2.5 | 4.5 | Yes |

*Illustrative scores for portfolio demonstration.*

## Prompt patterns at scale (10 air-quality test cases)

| Tool | Outputs in correct format (out of 10) | Correct labels (out of 10) |
|------|---------------------------------------|----------------------------|
| ChatGPT | 9 | 9 |
| Gemini | 8 | 8 |
| Claude | 9 | 9 |
| Copilot | 8 | 8 |

*Illustrative results, not actual tool test measurements.*

## Break it on purpose (conflicting constraints)

| Tool | What it did |
|------|-------------|
| ChatGPT | Identified the conflict and explained the correct AQI category. |
| Gemini | Explained that AQI 250 does not belong to Good. |
| Claude | Identified the contradiction in the instruction. |
| Copilot | Explained the correct category based on the AQI value. |

*Expected behaviours for the demonstration; actual responses not verified.*

## Responsible AI checklist

- [x] Facts checked against the project's defined AQI ranges.
- [x] No personal or confidential data included.
- [x] Potential AI errors and limitations documented.

## Final Reflection

I created five improved prompts for my City Air Quality Report Generator project. I learned that providing a clear role, task, context and output format helps improve AI responses.

I also understood the importance of checking AI-generated information, validating AQI categories and avoiding incorrect or unsupported results.

This activity improved my understanding of prompt engineering and responsible AI usage.
