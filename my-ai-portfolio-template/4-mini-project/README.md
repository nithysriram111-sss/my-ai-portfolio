# City Air Quality Report Generator – AI-16

## Problem
This application converts daily air-quality readings into a weekly public report for a selected city.

## Dataset
`data/air_quality.csv` is a synthetic learning dataset with 180 records for six Indian cities over 30 days. It is not live monitoring data.

## Technology
Python, Streamlit, Pandas, Plotly and Groq API.

## Setup
1. Install Python 3.10 or newer.
2. Open this folder in VS Code or a terminal.
3. Create and activate a virtual environment.
4. Install packages: `pip install -r requirements.txt`
5. Copy `.env.example` to `.env`.
6. Add your Groq API key to `.env`. Never upload `.env` to GitHub.
7. Run: `streamlit run app.py`

## AI workflow
Pandas validates the CSV, calculates weekly averages, and identifies the best and worst days. Python assigns the AQI category using the configured ranges. Only the calculated weekly summary is sent to Groq. The application rejects an AI response if its category differs from the Python-computed category.

## Prompt
See `prompts/report_prompt.txt`. The prompt requests a roughly 150-word report and exactly three general precautions.

## Model
Configured by `GROQ_MODEL` in `.env`; default in this starter project: `llama-3.3-70b-versatile`. Confirm model availability in your Groq account before deployment.

## Testing
See `test-log.md`. Run all test cases and replace Pending with actual Pass/Fail results. Record the prompt change and honest re-test outcome.

## Responsible AI
- The sample dataset is synthetic and not real-time air-quality information.
- No personal or confidential data should be uploaded.
- Precautions are general public-safety information, not medical treatment.
- AQI values outside 0–500 are rejected.
- Statistics and category assignment are computed by Pandas/Python, not the LLM.

## Deployment
Deploy the repository using Streamlit Community Cloud. Add `GROQ_API_KEY` under the app's Secrets settings; do not put the key in source code. Add the deployed app URL here after deployment.

## AQI category ranges used
Good: 0–50; Satisfactory: 51–100; Moderate: 101–200; Poor: 201–300; Very Poor: 301–400; Severe: 401–500.


link = https://my-ai-portfolio-nwm3hagxdqnmhbdqbtjmqe.streamlit.app/
