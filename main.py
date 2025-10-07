import nltk
from collections import Counter
import string
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.sentiment.vader import SentimentIntensityAnalyzer
 # import matplotlib.pyplot as plt (removed for no graph)
from nltk.stem import WordNetLemmatizer

# Download required resources
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('vader_lexicon')
nltk.download('wordnet')
nltk.download('omw-1.4')

# Read text
text = open('read.txt', encoding='utf-8').read()

# Lowercase + remove punctuation
lower_case = text.lower()
cleaned_text = lower_case.translate(str.maketrans('', '', string.punctuation))

# Tokenization
tokenized_words = word_tokenize(cleaned_text, "english")

# Remove stop words
filtered_words = [word for word in tokenized_words if word not in stopwords.words('english')]

# Lemmatization
lemmatizer = WordNetLemmatizer()
lemmatized_words = [lemmatizer.lemmatize(word) for word in filtered_words]

# Emotion detection
emotion_list = []
with open('emotions.txt', 'r') as file:
    for line in file:
        clear_line = line.replace("\n", '').replace(",", '').replace("'", '').strip()
        if ':' in clear_line:
            word, emotion = clear_line.split(':')
            if word in lemmatized_words:
                emotion_list.append(emotion)

w = Counter(emotion_list)

# Sentiment Analysis
def sentiment_analyse(sentiment_text):
    score = SentimentIntensityAnalyzer().polarity_scores(sentiment_text)
    compound = score['compound']

    if compound >= 0.05:
        print("Positive Sentiment 😀")
    elif compound <= -0.05:
        print("Negative Sentiment 😞")
    else:
        print("Neutral Vibe 😐")

    print(score)

sentiment_analyse(cleaned_text)



# Print word lists for debugging/analysis
print("Tokenized Words:", tokenized_words)
print("Filtered Words:", filtered_words)
print("Lemmatized Words:", lemmatized_words)
print("Emotion List:", emotion_list)

