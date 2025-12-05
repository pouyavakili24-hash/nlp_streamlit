# Streamlit Libraries
import streamlit as st

# NLP Libraries
import nltk
from nltk.stem.wordnet import WordNetLemmatizer
from textblob import TextBlob
import re

# Download required NLTK data
nltk.download('wordnet')
nltk.download('omw-1.4')

# ------------------------
# Streamlit App Layout
# ------------------------
st.title("NLP Sentiment Analyzer")
st.subheader("Enter text below for sentiment analysis:")

text_input = st.text_area("Your Text:")

# ------------------------
# Sentiment Analysis Logic
# ------------------------
if st.button("Analyze"):

    text = text_input

    # Keeping only Text and digits
    text = re.sub(r"[^A-Za-z0-9]", " ", text)
    # Removes Whitespaces
    text = re.sub(r"\'s", " ", text)
    # Removing Links
    text = re.sub(r"http\S+", " link ", text)
    # Removes Punctuations and Numbers
    text = re.sub(r"\b\d+(?:\.\d+)?\s+", "", text)

    # Splitting Text
    text = text.split()

    # Lemmatizer
    lemmatizer = WordNetLemmatizer()
    lemmatized_words = [lemmatizer.lemmatize(word) for word in text]

    # Join back to cleaned text
    text = " ".join(lemmatized_words)

    # Sentiment Prediction
    blob = TextBlob(text)
    result = blob.sentiment.polarity

    # Interpretation
    if result > 0:
        custom_emoji = ':blush:'
        st.success('Happy : {}'.format(custom_emoji))
    elif result < 0:
        custom_emoji = ':disappointed:'
        st.warning('Sad : {}'.format(custom_emoji))
    else:
        custom_emoji = ':confused:'
        st.info('Confused : {}'.format(custom_emoji))

    st.success("Polarity Score is: {}".format(result))
