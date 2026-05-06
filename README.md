# 💬 Sentiment Analyzer

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![TextBlob](https://img.shields.io/badge/TextBlob-NLP-blue?style=for-the-badge)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![Status](https://img.shields.io/badge/Status-Live-brightgreen?style=for-the-badge)

> An NLP-powered Sentiment Analyzer that detects Positive, Negative, and Neutral emotions in any text instantly — built in 1 day as part of my 30-Day AI/ML Challenge!

---

## 🎯 What It Does

- 📝 **Single Text Analysis** — Paste any review, tweet or comment
- 📋 **Bulk Analysis** — Analyze multiple reviews at once
- 📊 **Gauge Chart** — Visual sentiment score from -1 to +1
- 🥧 **Pie Chart** — Sentiment distribution for bulk reviews
- 📌 **Example Library** — Pre-loaded examples to try instantly

---

## 😊 Sentiment Categories

| Sentiment | Score Range | Example |
|-----------|------------|---------|
| 😊 Positive | +0.1 to +1.0 | "This product is amazing!" |
| 😐 Neutral | -0.1 to +0.1 | "The item arrived on time." |
| 😠 Negative | -1.0 to -0.1 | "Worst purchase ever!" |

---

## 🧠 How It Works

```
User enters text
      ↓
Text Cleaning (remove URLs, mentions, hashtags)
      ↓
TextBlob NLP Analysis
      ↓
Polarity Score (-1 to +1)
      ↓
Subjectivity Score (0 to 1)
      ↓
Sentiment Label + Gauge Chart
```

---

## 📊 Metrics Explained

| Metric | Range | Meaning |
|--------|-------|---------|
| Polarity | -1 to +1 | Negative → Neutral → Positive |
| Subjectivity | 0 to 1 | Objective → Subjective |
| Word Count | - | Total words in text |
| Sentence Count | - | Total sentences detected |

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core language |
| TextBlob | NLP sentiment analysis |
| Streamlit | Web interface + tabs |
| Plotly | Gauge + Pie charts |
| Pandas | Bulk data handling |
| Regex | Text cleaning |

---

## 🚀 How to Run Locally

**1. Clone the repository**
```bash
git clone https://github.com/uditnarayanmohanty1-tech/sentiment-analyzer.git
cd sentiment-analyzer
```

**2. Install dependencies**
```bash
pip install streamlit pandas plotly textblob
```

**3. Download TextBlob data**
```bash
python -m textblob.download_corpora
```

**4. Run the app**
```bash
python -m streamlit run app.py
```

**5. Open in browser**
```
http://localhost:8501
```

---

## 📁 Project Structure

```
sentiment-analyzer/
│
├── app.py              ← Main application
├── requirements.txt    ← Python dependencies
├── .gitignore          ← Git ignore file
└── README.md           ← Project documentation
```

---

## 🧪 Try These Examples

**Positive:**
> "This laptop is absolutely fantastic! Best purchase I ever made!"

**Negative:**
> "Worst product ever. Complete waste of money. Very disappointed."

**Neutral:**
> "The product arrived on time. It works as described."

**Bulk Analysis:**
```
This product is great!
Terrible experience, never buying again.
It was okay, nothing special.
Amazing service and fast delivery!
```

---

## 📅 30-Day AI/ML Challenge

This is **Day 7** of my 30-Day AI/ML Project Challenge!

| Day | Project | Tech |
|-----|---------|------|
| Day 1 | 📱 Spam SMS Detector | Naive Bayes + TF-IDF |
| Day 2 | 🎓 Student Grade Predictor | Linear Regression |
| Day 3 | 🧠 AI Quiz Generator | Groq API + LLaMA 3 |
| Day 4 | 🎬 Movie Recommender | Cosine Similarity |
| Day 5 | 📊 Data Dashboard | Plotly + Streamlit |
| Day 6 | 🏠 House Price Predictor | Random Forest |
| Day 7 | 💬 Sentiment Analyzer | TextBlob + NLP ← You are here |

---

## 👨‍💻 Author

**Udit Narayan Mohanty**
- 🎓 BTech CSE (AI/ML)
- 🐙 GitHub: [@uditnarayanmohanty1-tech](https://github.com/uditnarayanmohanty1-tech)

---

⭐ **Star this repo if you found it helpful!**

> *"Every day is a new project. Every project is a new skill."*
