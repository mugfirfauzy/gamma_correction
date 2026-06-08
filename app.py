import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Gamma Correction Grade Calculator", layout="wide", menu_items={"About": None})

st.markdown("""
<style>
    .stDeployButton { display: none !important; }
</style>
""", unsafe_allow_html=True)

st.title("Gamma Correction Grade Calculator")

# --- Sidebar: Parameters ---
with st.sidebar:
    st.header("Parameters")

    gamma = st.number_input("Gamma (γ)", value=0.75, min_value=0.01, step=0.05)
    x_min = st.number_input("Lowest class score (x_min)", value=40.0)
    x_max = st.number_input("Highest class score (x_max)", value=90.0)
    y_min = st.number_input("Target minimum grade", value=75.0)
    y_max = st.number_input("Target maximum grade", value=100.0)

    if x_max <= x_min:
        st.error("x_max must be greater than x_min")
        st.stop()
    if y_max <= y_min:
        st.error("y_max must be greater than y_min")
        st.stop()

# --- Main: Input Scores ---
col_input, col_chart = st.columns([1, 1.5])

with col_input:
    st.subheader("Input Scores")
    scores_text = st.text_area(
        "Enter student scores (one per line):",
        height=300,
        placeholder="40\n50\n65\n80\n90",
    )

    if scores_text.strip():
        try:
            raw_scores = [float(s.strip()) for s in scores_text.strip().split("\n") if s.strip()]
        except ValueError:
            st.error("Please enter only valid numbers.")
            st.stop()

        clamped = [max(x_min, min(x_max, x)) for x in raw_scores]
        ratios = [(x - x_min) / (x_max - x_min) for x in clamped]
        corrected = [y_min + (y_max - y_min) * (r ** gamma) for r in ratios]

        df = pd.DataFrame({
            "Raw Score": raw_scores,
            "Clamped": clamped,
            "Position": ratios,
            "Corrected Grade": corrected,
        })
        df.index = df.index + 1
        df.index.name = "Student"

        st.dataframe(
            df.style.format({"Position": "{:.4f}", "Corrected Grade": "{:.2f}"}),
            use_container_width=True,
        )

        # Summary
        st.subheader("Summary")
        st.metric("Students", len(raw_scores))
        col1, col2, col3 = st.columns(3)
        col1.metric("Raw Average", f"{np.mean(raw_scores):.2f}")
        col2.metric("Corrected Average", f"{np.mean(corrected):.2f}")
        col3.metric("Change", f"{np.mean(corrected) - np.mean(raw_scores):+.2f}")

        col1, col2 = st.columns(2)
        col1.metric("Raw Min / Max", f"{min(raw_scores):.0f} / {max(raw_scores):.0f}")
        col2.metric("Corrected Min / Max", f"{min(corrected):.2f} / {max(corrected):.2f}")

    else:
        raw_scores = []
        st.info("Enter scores on the left to see results.")

# --- Chart ---
with col_chart:
    if raw_scores:
        st.subheader("Raw vs Corrected Scores")

        fig, ax = plt.subplots(figsize=(8, 5))
        x_indices = np.arange(1, len(raw_scores) + 1)
        width = 0.35

        ax.bar(x_indices - width / 2, raw_scores, width, label="Raw", color="#4A90D9", alpha=0.8)
        ax.bar(x_indices + width / 2, corrected, width, label="Corrected", color="#E5634D", alpha=0.8)

        ax.set_xlabel("Student")
        ax.set_ylabel("Score")
        ax.set_xticks(x_indices)
        ax.legend()
        ax.set_ylim(0, max(max(raw_scores), max(corrected)) + 10)

        st.pyplot(fig)

        # Gamma curve
        st.subheader("Gamma Correction Curve")
        fig2, ax2 = plt.subplots(figsize=(8, 4))
        x_curve = np.linspace(0, 1, 200)
        y_curve = y_min + (y_max - y_min) * (x_curve ** gamma)

        ax2.plot(x_curve * 100, y_curve, color="#E5634D", linewidth=2)
        ax2.axhline(y=y_min, color="gray", linestyle="--", alpha=0.5)
        ax2.axhline(y=y_max, color="gray", linestyle="--", alpha=0.5)
        ax2.set_xlabel("Raw Position (%)")
        ax2.set_ylabel("Corrected Grade")
        ax2.set_title(f"γ = {gamma}")

        st.pyplot(fig2)
