import streamlit as st
import pandas as pd
import plotly.express as px

# Dashboard ka Title
st.title("🎬 Netflix Interactive Dashboard")

# Data Load (Sahi path check karlein)
df = pd.read_csv("data/netflix_titles.csv")

# 1. Sidebar - Filters
st.sidebar.header("Filter Content")
content_type = st.sidebar.multiselect("Select Type:", options=df["type"].unique(), default=df["type"].unique())
filtered_df = df[df["type"].isin(content_type)]

# 2. Key Metrics
st.subheader("Quick Stats")
col1, col2 = st.columns(2)
col1.metric("Total Titles", len(filtered_df))
col2.metric("Total Countries", filtered_df['country'].nunique())

# 3. Pie Chart - Distribution of Movies vs TV Shows
st.subheader("Content Distribution")
fig_pie = px.pie(filtered_df, names='type', hole=0.4, color_discrete_sequence=['#E50914', '#221F1F'])
st.plotly_chart(fig_pie)

# 4. Bar Chart - Top 10 Genres
st.subheader("Top 10 Genres")
top_genres = filtered_df['listed_in'].str.split(', ').explode().value_counts().head(10)
fig_bar = px.bar(top_genres, x=top_genres.index, y=top_genres.values, labels={'x': 'Genre', 'y': 'Count'})
st.plotly_chart(fig_bar)