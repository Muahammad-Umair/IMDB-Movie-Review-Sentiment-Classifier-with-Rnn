import streamlit as st
import tensorflow as tf
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.datasets import imdb

# --- Configuration ---
vocab_size = 10000
max_length = 200

# --- Load IMDB word index ---
word_index = imdb.get_word_index()
reverse_word_index = {value: key for (key, value) in word_index.items()}

# --- Load trained model ---
model = tf.keras.models.load_model('rnn_imdb_model.h5')  # Adjust path if needed

# --- Preprocess the input text ---
def preprocess_text(text):
    words = text.lower().split()
    encoded = [word_index.get(word, 2) for word in words]  # 2 is the index for "unknown"
    padded = pad_sequences([encoded], maxlen=max_length, padding='post', truncating='post')
    return padded

# --- Streamlit UI ---
st.title("🎬 IMDB Movie Review Sentiment Classifier")
st.write("Enter a movie review below to predict if it's **positive** or **negative**.")

user_input = st.text_area("Enter movie review here:", height=150)

if st.button("Predict Sentiment"):
    if user_input.strip() == "":
        st.warning("Please enter a review.")
    else:
        processed = preprocess_text(user_input)
        prediction = model.predict(processed)[0][0]
        sentiment = "Positive 😊" if prediction >= 0.5 else "Negative 😞"
        st.success(f"**Prediction:** {sentiment} ({prediction:.2f})")
