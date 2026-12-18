import os
import json
import re
from datetime import date

import pandas as pd
import plotly.express as px
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

st.set_page_config(page_title="City Air Quality Report Generator", page_icon="🌍", layout="wide")

REQUIRED_COLUMNS = ["date", "city", "pm25", "pm10", "no2", "aqi"]

# CPCB AQI category ranges used in this project.
AQI_RANGES = [
    (0, 50, "Good"),
    (51, 100, "Satisfactory"),
    (101, 200, "Moderate"),
    (201, 300, "Poor"),
    (301, 400, "Very Poor"),
    (401, 500, "Severe"),
]

def get_aqi_category(value):
    """Return the category calculated by Python, not by the AI."""
    value = float(value)
    for low, high, category in AQI_RANGES:
        if low <= value <= high:
            return category
    return None

def load_and_validate_data(uploaded_file):
    """Read CSV and check required columns and values."""
    if uploaded_file is None:
        data = pd.read_csv("data/air_quality.csv")
    else:
        data = pd.read_csv(uploaded_file)

    if data.empty:
        raise ValueError("The uploaded CSV is empty.")

    missing = [column for column in REQUIRED_COLUMNS if column not in data.columns]
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(missing))

    data = data[REQUIRED_COLUMNS].copy()
    data["date"] = pd.to_datetime(data["date"], errors="coerce")
    if data["date"].isna().any():
        raise ValueError("Some dates are invalid. Use YYYY-MM-DD format.")

    data["city"] = data["city"].astype(str).str.strip()
    if (data["city"] == "").any():
        raise ValueError("City names cannot be empty.")

    for column in ["pm25", "pm10", "no2", "aqi"]:
        data[column] = pd.to_numeric(data[column], errors="coerce")
        if data[column].isna().any():
            raise ValueError(f"Column '{column}' contains missing or non-numeric values.")
        if (data[column] < 0).any():
            raise ValueError(f"Column '{column}' cannot contain negative values.")

    # AQI above 500 is outside the official scale: flag it rather than invent a category.
    if (data["aqi"] > 500).any():
        raise ValueError("AQI values above 500 are outside the supported AQI scale (0–500). Please correct or review these rows.")

    data["aqi_category"] = data["aqi"].apply(get_aqi_category)
    return data.sort_values("date")

def get_week_start_options(data):
    dates = data["date"].dt.to_period("W-SUN").apply(lambda p: p.start_time)
    return sorted(dates.unique())

def weekly_city_data(data, city, week_start):
    week_end = week_start + pd.Timedelta(days=6)
    selected = data[
        (data["city"] == city)
        & (data["date"] >= week_start)
        & (data["date"] <= week_end)
    ].copy()
    return selected.sort_values("date")

def make_statistics(weekly):
    if weekly.empty:
        return None
    averages = weekly[["pm25", "pm10", "no2", "aqi"]].mean().round(2)
    worst = weekly.loc[weekly["aqi"].idxmax()]
    best = weekly.loc[weekly["aqi"].idxmin()]
    return {
        "averages": averages.to_dict(),
        "worst_day": worst["date"].strftime("%Y-%m-%d"),
        "worst_aqi": int(worst["aqi"]),
        "worst_category": worst["aqi_category"],
        "best_day": best["date"].strftime("%Y-%m-%d"),
        "best_aqi": int(best["aqi"]),
        "best_category": best["aqi_category"],
        "days_recorded": int(len(weekly)),
    }

def call_groq(prompt):
    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except (KeyError, FileNotFoundError):
        api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError("Groq API key not found.")

    client = Groq(api_key=api_key)

    model = st.secrets.get(
        "GROQ_MODEL",
        os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
    )

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "You write clear, cautious public air-quality information. Treat supplied statistics as the only source of facts. Never invent measurements or medical treatment advice."
            },
            {"role": "user", "content": prompt}
        ],
        temperature=0.2,
    )

    return response.choices[0].message.content

def extract_json(text):
    """Handle a model response that includes JSON inside a code fence."""
    cleaned = text.strip()
    cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned)
    cleaned = re.sub(r"\s*```$", "", cleaned)
    return json.loads(cleaned)

st.title("🌍 City Air Quality Report Generator")
st.write("Upload daily air-quality readings, explore weekly statistics and generate a citizen-friendly report.")

uploaded = st.file_uploader("Upload air_quality.csv", type=["csv"])
try:
    df = load_and_validate_data(uploaded)
except Exception as error:
    st.error(str(error))
    st.stop()

st.success(f"Dataset loaded successfully: {len(df)} rows and {df['city'].nunique()} cities.")
with st.expander("Preview dataset"):
    st.dataframe(df, use_container_width=True)

cities_available = sorted(df["city"].unique().tolist())
week_starts = get_week_start_options(df)
if not cities_available or not week_starts:
    st.warning("No city or date information is available.")
    st.stop()

left, right = st.columns(2)
with left:
    selected_city = st.selectbox("Select a city", cities_available)
with right:
    selected_week = st.selectbox(
        "Select a week (week starts Monday)",
        week_starts,
        format_func=lambda d: pd.Timestamp(d).strftime("%d %b %Y"),
    )

selected_week = pd.Timestamp(selected_week)
week_data = weekly_city_data(df, selected_city, selected_week)
stats = make_statistics(week_data)

if week_data.empty:
    st.warning("No readings are available for this city and week.")
    st.stop()

st.subheader(f"Weekly results – {selected_city}")
st.caption(f"Week: {selected_week:%d %b %Y} to {(selected_week + pd.Timedelta(days=6)):%d %b %Y}. Days recorded: {stats['days_recorded']}/7.")
m1, m2, m3, m4 = st.columns(4)
m1.metric("Average AQI", f"{stats['averages']['aqi']:.1f}")
m2.metric("Average PM2.5", f"{stats['averages']['pm25']:.1f} µg/m³")
m3.metric("Average PM10", f"{stats['averages']['pm10']:.1f} µg/m³")
m4.metric("Average NO₂", f"{stats['averages']['no2']:.1f} µg/m³")

c1, c2 = st.columns(2)
c1.info(f"Best day: {stats['best_day']} (AQI {stats['best_aqi']} – {stats['best_category']})")
c2.warning(f"Worst day: {stats['worst_day']} (AQI {stats['worst_aqi']} – {stats['worst_category']})")

st.subheader("AQI trend")
fig = px.line(week_data, x="date", y="aqi", markers=True, title=f"Daily AQI – {selected_city}")
# Background bands for the six AQI categories.
bands = [
    (0, 50, "Good"), (50, 100, "Satisfactory"), (100, 200, "Moderate"),
    (200, 300, "Poor"), (300, 400, "Very Poor"), (400, 500, "Severe")
]
for low, high, label in bands:
    fig.add_hrect(y0=low, y1=high, opacity=0.08, line_width=0, annotation_text=label, annotation_position="top left")
fig.update_layout(yaxis_title="AQI", xaxis_title="Date", yaxis_range=[0, 500])
st.plotly_chart(fig, use_container_width=True)

st.subheader("AI weekly public report")
st.caption("Pandas calculates every statistic and AQI category. Groq only writes the explanation using those calculated values.")
if st.button("Generate weekly report", type="primary"):
    category = get_aqi_category(stats["averages"]["aqi"])
    # The weekly average may be fractional; the same ranges are used for its category.
    safe_stats = {
        "city": selected_city,
        "week_start": selected_week.strftime("%Y-%m-%d"),
        "week_end": (selected_week + pd.Timedelta(days=6)).strftime("%Y-%m-%d"),
        "days_recorded": stats["days_recorded"],
        "averages": stats["averages"],
        "best_day": {k: stats[k] for k in ["best_day", "best_aqi", "best_category"]},
        "worst_day": {k: stats[k] for k in ["worst_day", "worst_aqi", "worst_category"]},
        "weekly_average_aqi_category": category,
    }
    prompt = f"""
Use only this calculated data: {json.dumps(safe_stats)}.
Return valid JSON only, with exactly these keys:
"category", "report", "precautions".
"category" must be exactly the supplied weekly_average_aqi_category.
"report" must be about 150 words, written for the general public. Mention the city, date range, number of recorded days, average AQI and its category, best and worst days. If fewer than 7 days are present, clearly say the report is based only on available readings and do not imply missing days were measured.
"precautions" must be a JSON array of exactly 3 general, practical, non-medical safety precautions appropriate to the supplied AQI category. Do not give treatment advice.
Do not calculate or change any numbers or categories.
"""
    with st.spinner("Asking Groq to write the report..."):
        try:
            raw = call_groq(prompt)
            result = extract_json(raw)
            if not isinstance(result, dict) or not all(k in result for k in ["category", "report", "precautions"]):
                raise ValueError("AI response is missing required fields.")
            if result["category"] != category:
                raise ValueError("AI category did not match the category calculated by Pandas. Output rejected.")
            if not isinstance(result["precautions"], list) or len(result["precautions"]) != 3:
                raise ValueError("AI did not return exactly three precautions.")
            st.session_state["report_result"] = result
            st.session_state["report_stats"] = safe_stats
        except Exception as error:
            st.error(f"Could not generate a valid report: {error}")

if "report_result" in st.session_state:
    result = st.session_state["report_result"]
    st.markdown("### Weekly report")
    st.write(result["report"])
    st.markdown(f"**Pandas-verified AQI category: {result['category']}**")
    st.markdown("### Three general precautions")
    for number, item in enumerate(result["precautions"], start=1):
        st.write(f"{number}. {item}")
    download_text = (
        f"CITY AIR QUALITY WEEKLY REPORT\n"
        f"City: {selected_city}\n"
        f"Week starting: {selected_week:%Y-%m-%d}\n"
        f"Verified AQI category: {result['category']}\n\n"
        f"{result['report']}\n\n"
        f"PRECAUTIONS\n" + "\n".join(f"{i}. {p}" for i, p in enumerate(result["precautions"], 1))
        + "\n\nSource: Uploaded or sample dataset. Date range: "
        + f"{selected_week:%Y-%m-%d} to {(selected_week + pd.Timedelta(days=6)):%Y-%m-%d}."
    )
    st.download_button("Download report as TXT", download_text, file_name=f"{selected_city}_weekly_air_quality_report.txt", mime="text/plain")

st.subheader("Compare two cities")
compare_a = st.selectbox("First city", cities_available, key="compare_a")
compare_b = st.selectbox("Second city", cities_available, index=min(1, len(cities_available)-1), key="compare_b")
if st.button("Compare cities"):
    rows_for_comparison = []
    for city_name in [compare_a, compare_b]:
        city_week = weekly_city_data(df, city_name, selected_week)
        if not city_week.empty:
            city_stats = make_statistics(city_week)
            rows_for_comparison.append({
                "city": city_name,
                "average_aqi": city_stats["averages"]["aqi"],
                "category": get_aqi_category(city_stats["averages"]["aqi"]),
                "days_recorded": city_stats["days_recorded"],
            })
    if compare_a == compare_b:
        st.warning("Please select two different cities.")
    elif len(rows_for_comparison) != 2:
        st.warning("One or both cities have no readings for this week.")
    else:
        comparison_prompt = (
            "Write one short paragraph comparing these two cities for the same week. "
            "Use only these Pandas-calculated values and do not invent facts: "
            + json.dumps(rows_for_comparison)
            + ". State which city has the lower average AQI. Do not give medical advice."
        )
        try:
            st.write(call_groq(comparison_prompt))
        except Exception as error:
            st.error(f"City comparison could not be generated: {error}")

st.caption("AQI categories follow the ranges configured in this project. Synthetic sample data is for learning and is not a real-time pollution report.")
