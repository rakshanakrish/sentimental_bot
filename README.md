# 🧠 Sentimental Bot 2

*A Streamlit app for sentiment and emotion analysis using NLTK*

---

## 📖 Overview

**Sentimental Bot 2** is a simple yet powerful web app that analyzes the **sentiment** and **emotions** behind user-entered text.
It uses:

* **VADER Sentiment Analyzer** for polarity scoring
* A custom **emotion lexicon** (`emotions.txt`) for emotion detection
* **Streamlit** for an interactive, browser-based interface

---

## 🚀 Features

✅ Sentiment analysis (Positive / Negative / Neutral)
✅ Emotion detection with bar chart visualization
✅ Tokenization, stopword removal, and lemmatization
✅ Lightweight, fast, and easy to deploy on **Hugging Face Spaces** or **Streamlit Cloud**

---

## 🛠️ Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/<your-username>/sentimental-bot2.git
   cd sentimental-bot2
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Run the app**

   ```bash
   streamlit run main.py
   ```

---

## 📦 Requirements

Listed in `requirements.txt`, typically:

```
streamlit
nltk>=3.9
```

If you run locally, make sure NLTK data is available:

```python
import nltk
nltk.download('vader_lexicon')
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')
```

---

## 💬 How It Works

1. User enters a text in the Streamlit text box
2. The text is pre-processed:

   * Lowercased
   * Tokenized
   * Stopwords removed
   * Words lemmatized
3. Emotion words are mapped via `emotions.txt`
4. Sentiment polarity is computed with VADER
5. Results are displayed with charts and scores

---

## 🧩 File Structure

```
📂 sentimental-bot2
 ┣ 📜 main.py             # Main Streamlit app
 ┣ 📜 emotions.txt        # Emotion lexicon
 ┣ 📜 requirements.txt    # Dependencies
 ┗ 📜 README.md           # Project info
```

---

## 🧠 Example Output

* Sentiment: **Positive 😀**
* Emotions: {‘happy’: 4, ‘excited’: 2}
* Compound score: `0.72`

---

## ☁️ Deployment

You can deploy this app easily on:

* [Hugging Face Spaces](https://huggingface.co/spaces)
* [Streamlit Cloud](https://streamlit.io/cloud)

Simply upload your files and ensure:

* `requirements.txt` is present
* Entry point is `main.py`

---

## 👨‍💻 Author

**Rakshanakrish**
📧 Feel free to reach out for improvements or collaborations!

---

## 📜 License

MIT License © 2025 Krishnan

