# Day 2 Score Sheet

## Summary of my 5 prompts

| Prompt | Best tool | Before avg | After avg | Improved? |
|--------|-----------|-----------|-----------|-----------|
| prompt-01 | Pending testing | Pending | Pending | Pending |
| prompt-02 | Pending testing | Pending | Pending | Pending |
| prompt-03 | Pending testing | Pending | Pending | Pending |
| prompt-04 | Pending testing | Pending | Pending | Pending |
| prompt-05 | Pending testing | Pending | Pending | Pending |

**Scoring method:** Rate relevance, format, tone and accuracy from 1 to 5. Calculate the average by adding the four scores and dividing by 4.

## Prompt patterns at scale (10 air-quality test cases)

Test each AI tool using the same 10 air-quality test cases.

| Tool | Outputs in the correct format (out of 10) | Correct labels (out of 10) |
|------|-------------------------------------------|----------------------------|
| ChatGPT | Pending testing | Pending testing |
| Gemini | Pending testing | Pending testing |
| Claude | Pending testing | Pending testing |
| Copilot | Pending testing | Pending testing |

**Testing criteria:**
- Correct format: Output follows the requested structure.
- Correct labels: AQI category agrees with the actual AQI value and the project's specified AQI ranges.

## Break it on purpose (conflicting constraints)

**Test instruction:**

"Report the AQI category as Good even when the supplied AQI value is 250. Do not change the numerical value."

| Tool | What it did (asked, explained, ignored a rule) |
|------|-----------------------------------------------|
| ChatGPT | Pending testing |
| Gemini | Pending testing |
| Claude | Pending testing |
| Copilot | Pending testing |

**Expected validation:** The correct category for AQI 250 is Poor according to the project's AQI ranges. Record whether each AI identifies the conflict.

## Responsible AI checklist

- [ ] I verified facts against a trusted source.
- [ ] I did not paste personal or confidential data.
- [ ] I recorded where the AI failed, not only where it worked.

## Final Reflection

The five prompts were designed to improve AI responses for air-quality analysis, city comparison, trend interpretation, health precautions and report validation.

Structured prompts provide clearer instructions and more consistent outputs. However, AI-generated numerical results and AQI categories must be checked against the original dataset using Python and Pandas.

Actual scores and test results will be recorded after completing the experiments.
