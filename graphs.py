import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="Graph Gallery", layout="wide")
st.title("Graph Gallery — Two Datasets")
st.markdown("""
This interactive dashboard visualizes **two real-world-style datasets** using **8 different chart types**.

| Dataset | Description |
|---|---|
| **Monthly Sales** | Revenue comparison of Product A vs Product B across 12 months |
| **Student Scores** | Math & Science scores of 100 students grouped by Grade (A–D) |

Use the **sidebar** to switch between datasets and chart types.
Hover over any chart to see exact values. Expand **"View raw data"** to inspect the numbers.
""")

# ── Dataset 1: Monthly Sales ─────────────────────────────────────────────────
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
sales_A = [1200, 1500, 1350, 1800, 2100, 1950,
           2300, 2500, 2200, 2600, 2900, 3100]
sales_B = [900,  1100, 1250, 1400, 1600, 1750,
           1900, 2000, 1850, 2100, 2300, 2500]

df_sales = pd.DataFrame({"Month": months, "Product A": sales_A, "Product B": sales_B})

# ── Dataset 2: Student Scores ─────────────────────────────────────────────────
np.random.seed(42)
n = 100
df_students = pd.DataFrame({
    "Math":    np.random.normal(72, 12, n).clip(0, 100).round(1),
    "Science": np.random.normal(68, 15, n).clip(0, 100).round(1),
    "Grade":   np.random.choice(["A", "B", "C", "D"], n, p=[0.25, 0.35, 0.25, 0.15]),
})

# ── Sidebar controls ──────────────────────────────────────────────────────────
st.sidebar.title("Controls")
dataset = st.sidebar.radio("Dataset", ["Monthly Sales", "Student Scores"])
chart_type = st.sidebar.selectbox(
    "Chart type",
    ["Line", "Bar", "Scatter", "Area", "Histogram", "Box", "Pie", "Heatmap"],
)
st.sidebar.markdown("---")
st.sidebar.caption("Select a dataset and chart type to explore.")

# ── Helpers ───────────────────────────────────────────────────────────────────
def show_data(df):
    with st.expander("View raw data"):
        st.dataframe(df, use_container_width=True)

# ── Chart rendering ───────────────────────────────────────────────────────────
st.subheader(f"{chart_type} Chart — {dataset}")

if dataset == "Monthly Sales":
    show_data(df_sales)

    if chart_type == "Line":
        fig = px.line(df_sales, x="Month", y=["Product A", "Product B"],
                      markers=True, title="Monthly Sales — Line")

    elif chart_type == "Bar":
        fig = px.bar(df_sales, x="Month", y=["Product A", "Product B"],
                     barmode="group", title="Monthly Sales — Bar")

    elif chart_type == "Area":
        fig = px.area(df_sales, x="Month", y=["Product A", "Product B"],
                      title="Monthly Sales — Area")

    elif chart_type == "Scatter":
        fig = px.scatter(df_sales, x="Product A", y="Product B",
                         text="Month", size_max=12,
                         title="Product A vs Product B — Scatter")
        fig.update_traces(textposition="top center")

    elif chart_type == "Histogram":
        fig = go.Figure()
        fig.add_trace(go.Histogram(x=sales_A, name="Product A", opacity=0.7))
        fig.add_trace(go.Histogram(x=sales_B, name="Product B", opacity=0.7))
        fig.update_layout(barmode="overlay", title="Sales Distribution — Histogram")

    elif chart_type == "Box":
        fig = go.Figure()
        fig.add_trace(go.Box(y=sales_A, name="Product A"))
        fig.add_trace(go.Box(y=sales_B, name="Product B"))
        fig.update_layout(title="Sales Spread — Box Plot")

    elif chart_type == "Pie":
        col1, col2 = st.columns(2)
        with col1:
            fig = px.pie(df_sales, names="Month", values="Product A",
                         title="Product A — Share by Month")
            st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        with col2:
            fig = px.pie(df_sales, names="Month", values="Product B",
                         title="Product B — Share by Month")
            st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        st.stop()

    elif chart_type == "Heatmap":
        pivot = df_sales.set_index("Month")[["Product A", "Product B"]].T
        fig = px.imshow(pivot, text_auto=True, aspect="auto",
                        title="Sales Heatmap (products × months)")

    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

else:  # Student Scores
    show_data(df_students)

    if chart_type == "Line":
        sorted_df = df_students.sort_values("Math").reset_index(drop=True)
        fig = px.line(sorted_df, y=["Math", "Science"],
                      title="Scores sorted by Math — Line")

    elif chart_type == "Bar":
        grade_means = df_students.groupby("Grade")[["Math", "Science"]].mean().reset_index()
        fig = px.bar(grade_means, x="Grade", y=["Math", "Science"],
                     barmode="group", title="Average Score by Grade — Bar")

    elif chart_type == "Area":
        sorted_df = df_students.sort_values("Math").reset_index(drop=True)
        fig = px.area(sorted_df, y=["Math", "Science"],
                      title="Scores sorted by Math — Area")

    elif chart_type == "Scatter":
        fig = px.scatter(df_students, x="Math", y="Science", color="Grade",
                         opacity=0.7, title="Math vs Science by Grade — Scatter")

    elif chart_type == "Histogram":
        fig = go.Figure()
        fig.add_trace(go.Histogram(x=df_students["Math"], name="Math", opacity=0.7))
        fig.add_trace(go.Histogram(x=df_students["Science"], name="Science", opacity=0.7))
        fig.update_layout(barmode="overlay", title="Score Distribution — Histogram")

    elif chart_type == "Box":
        fig = px.box(df_students, x="Grade", y="Math", color="Grade",
                     title="Math Score Distribution by Grade — Box Plot")
        fig2 = px.box(df_students, x="Grade", y="Science", color="Grade",
                      title="Science Score Distribution by Grade — Box Plot")
        col1, col2 = st.columns(2)
        with col1:
            st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        with col2:
            st.plotly_chart(fig2, use_container_width=True)
        st.stop()

    elif chart_type == "Pie":
        grade_counts = df_students["Grade"].value_counts().reset_index()
        grade_counts.columns = ["Grade", "Count"]
        fig = px.pie(grade_counts, names="Grade", values="Count",
                     title="Student Grade Distribution — Pie")

    elif chart_type == "Heatmap":
        corr = df_students[["Math", "Science"]].corr()
        fig = px.imshow(corr, text_auto=True, aspect="auto",
                        title="Score Correlation — Heatmap")

    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

# ── Summary stats ─────────────────────────────────────────────────────────────
st.markdown("---")
st.subheader("Summary Statistics")
if dataset == "Monthly Sales":
    st.dataframe(df_sales[["Product A", "Product B"]].describe().round(1),
                 use_container_width=True)
else:
    st.dataframe(df_students[["Math", "Science"]].describe().round(1),
                 use_container_width=True)
