import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from textblob import TextBlob
import re

# ── Helper Functions ──────────────────────────────────────────
def clean_text(text):
    text = re.sub(r'http\S+', '', text)
    text = re.sub(r'@\w+', '', text)
    text = re.sub(r'#\w+', '', text)
    return text.strip()

def analyze_sentiment(text):
    cleaned = clean_text(text)
    blob = TextBlob(cleaned)
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity

    if polarity > 0.1:
        sentiment = "Positive"
        emoji = "😊"
        color = "success"
    elif polarity < -0.1:
        sentiment = "Negative"
        emoji = "😠"
        color = "error"
    else:
        sentiment = "Neutral"
        emoji = "😐"
        color = "info"

    confidence = abs(polarity) * 100
    return sentiment, emoji, color, polarity, subjectivity, confidence

# ── App Config ────────────────────────────────────────────────
st.set_page_config(page_title="Sentiment Analyzer", page_icon="💬", layout="wide")
st.title("💬 Sentiment Analyzer")
st.write("Analyze the emotion and sentiment behind any text instantly!")
st.caption("Day 7 of 30-Day AI/ML Challenge by Udit Narayan Mohanty")
st.divider()

# ── Tabs ──────────────────────────────────────────────────────
tab1, tab2, tab3 = st.tabs(["📝 Single Text", "📋 Bulk Analysis", "📊 Examples"])

# ── Tab 1: Single Text ────────────────────────────────────────
with tab1:
    st.subheader("📝 Analyze Single Text")
    user_text = st.text_area("Enter any text, review, or tweet:", height=150,
                              placeholder="e.g. This product is absolutely amazing! I love it!")

    if st.button("🔍 Analyze Sentiment", use_container_width=True):
        if user_text.strip() == "":
            st.warning("Please enter some text!")
        else:
            sentiment, emoji, color, polarity, subjectivity, confidence = analyze_sentiment(user_text)

            st.divider()
            col1, col2, col3 = st.columns(3)

            with col1:
                if color == "success":
                    st.success(f"## {emoji} {sentiment}")
                elif color == "error":
                    st.error(f"## {emoji} {sentiment}")
                else:
                    st.info(f"## {emoji} {sentiment}")

            with col2:
                st.metric("📊 Polarity Score", f"{polarity:.3f}",
                         help="-1 = Very Negative, 0 = Neutral, +1 = Very Positive")

            with col3:
                st.metric("🎭 Subjectivity", f"{subjectivity:.3f}",
                         help="0 = Objective, 1 = Very Subjective")

            st.divider()

            # Gauge Chart
            fig = go.Figure(go.Indicator(
                mode="gauge+number",
                value=polarity,
                domain={'x': [0, 1], 'y': [0, 1]},
                title={'text': "Sentiment Score", 'font': {'size': 20}},
                gauge={
                    'axis': {'range': [-1, 1]},
                    'bar': {'color': "#00F7FF"},
                    'steps': [
                        {'range': [-1, -0.1], 'color': "#FF4B4B"},
                        {'range': [-0.1, 0.1], 'color': "#FFD700"},
                        {'range': [0.1, 1], 'color': "#00CC88"},
                    ],
                    'threshold': {
                        'line': {'color': "white", 'width': 4},
                        'thickness': 0.75,
                        'value': polarity
                    }
                }
            ))
            fig.update_layout(
                height=300,
                template='plotly_dark',
                paper_bgcolor='rgba(0,0,0,0)'
            )
            st.plotly_chart(fig, use_container_width=True)

            # Word count stats
            words = user_text.split()
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("📝 Word Count", len(words))
            with col2:
                st.metric("🔤 Character Count", len(user_text))
            with col3:
                st.metric("📖 Sentence Count", len(TextBlob(user_text).sentences))

# ── Tab 2: Bulk Analysis ──────────────────────────────────────
with tab2:
    st.subheader("📋 Analyze Multiple Reviews at Once")
    st.write("Enter one review per line:")

    bulk_text = st.text_area("Enter multiple texts (one per line):", height=200,
                              placeholder="This product is great!\nTerrible experience, never buying again.\nIt was okay, nothing special.")

    if st.button("🔍 Analyze All", use_container_width=True):
        if bulk_text.strip() == "":
            st.warning("Please enter some text!")
        else:
            lines = [line.strip() for line in bulk_text.split('\n') if line.strip()]
            results = []

            for line in lines:
                sentiment, emoji, color, polarity, subjectivity, confidence = analyze_sentiment(line)
                results.append({
                    'Text': line[:60] + '...' if len(line) > 60 else line,
                    'Sentiment': f"{emoji} {sentiment}",
                    'Polarity': round(polarity, 3),
                    'Subjectivity': round(subjectivity, 3),
                })

            results_df = pd.DataFrame(results)
            st.divider()

            # Summary
            sentiments = [r['Sentiment'] for r in results]
            pos = sum(1 for s in sentiments if 'Positive' in s)
            neg = sum(1 for s in sentiments if 'Negative' in s)
            neu = sum(1 for s in sentiments if 'Neutral' in s)

            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("📊 Total Reviews", len(lines))
            with col2:
                st.metric("😊 Positive", pos)
            with col3:
                st.metric("😠 Negative", neg)
            with col4:
                st.metric("😐 Neutral", neu)

            # Pie Chart
            fig = px.pie(
                values=[pos, neg, neu],
                names=['Positive', 'Negative', 'Neutral'],
                color_discrete_map={
                    'Positive': '#00CC88',
                    'Negative': '#FF4B4B',
                    'Neutral': '#FFD700'
                },
                template='plotly_dark',
                hole=0.4
            )
            fig.update_layout(height=350)
            st.plotly_chart(fig, use_container_width=True)

            # Results Table
            st.subheader("📋 Detailed Results")
            st.dataframe(results_df, use_container_width=True)

# ── Tab 3: Examples ───────────────────────────────────────────
with tab3:
    st.subheader("📊 Try These Examples")

    examples = [
        ("Product Review", "This laptop is absolutely fantastic! Best purchase I ever made. Highly recommend!"),
        ("Negative Review", "Worst product ever. Complete waste of money. Very disappointed with the quality."),
        ("Neutral Review", "The product arrived on time. It works as described. Nothing special."),
        ("Tweet", "Just watched the new movie. It was okay I guess. Some parts were good some were boring."),
        ("Restaurant Review", "Amazing food and excellent service! Will definitely come back again!"),
        ("App Review", "The app keeps crashing and is very slow. Please fix these bugs urgently!"),
    ]

    for title, example in examples:
        with st.expander(f"📌 {title}"):
            st.write(f"**Text:** {example}")
            sentiment, emoji, color, polarity, subjectivity, confidence = analyze_sentiment(example)
            if color == "success":
                st.success(f"{emoji} **{sentiment}** | Polarity: {polarity:.3f}")
            elif color == "error":
                st.error(f"{emoji} **{sentiment}** | Polarity: {polarity:.3f}")
            else:
                st.info(f"{emoji} **{sentiment}** | Polarity: {polarity:.3f}")
            if st.button(f"Try this →", key=title):
                st.session_state['example_text'] = example

st.divider()
st.caption("Built with Python + TextBlob + Streamlit + Plotly | Udit Narayan Mohanty")