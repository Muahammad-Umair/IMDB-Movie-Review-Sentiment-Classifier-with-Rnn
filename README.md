# IMDB-Movie-Review-Sentiment-Classifier-with-Rnn

<img width="1439" height="803" alt="Screenshot 2025-08-05 at 6 21 28 PM" src="https://github.com/user-attachments/assets/7d83dce9-2d32-473d-a324-e1c8c06c7297" />

# IMDB Sentiment Classification with RNN and Streamlit

This project performs sentiment analysis on movie reviews from the IMDB dataset using a Recurrent Neural Network (RNN). The trained model is integrated with a simple Streamlit UI to accept user input and predict whether the entered text expresses a **positive** or **negative** sentiment.

## 📁 Project Structure

```
├── experiment.ipynb        # Jupyter notebook for training and testing the model
├── prediction.py           # Streamlit-based UI for live sentiment prediction
└── README.md               # Project documentation
```

## 🚀 Features

- Sentiment prediction (positive or negative) using IMDB dataset
- RNN model built with Keras (TensorFlow backend)
- Streamlit UI for easy interaction
- Live text input and prediction from users
- Trained model saved and reused for fast prediction

## 📦 Requirements

Make sure you have Python installed (preferably 3.11+), then install the dependencies:


```bash
pip install streamlit tensorflow numpy pandas
```

## 🧠 Training the Model

To train the RNN model using the IMDB dataset:

1. Open the `experiment.ipynb` file in Jupyter Notebook or Google Colab.
2. Run the cells to load data, preprocess, train, and evaluate the model.
3. The trained model will be saved in the `saved_model` folder.

## 🧪 Testing & Evaluation

The `experiment.ipynb` notebook also includes model evaluation metrics such as:

- Accuracy
- Loss
- Confusion matrix (if added)
- Prediction examples

## 💻 Running the Streamlit App

To launch the UI and use the model for live predictions:

```bash
streamlit run prediction.py
```

This will open a local server (usually at http://localhost:8501) in your browser. You can input any movie review text and receive a sentiment prediction instantly.

## 📝 Example Usage

Enter a movie review like:

> *"The movie had great acting and a gripping storyline!"*

The model will output:

> **Predicted Sentiment: Positive** ✅

Or

> *"The plot was dull and the characters were unconvincing."*

Will result in:

> **Predicted Sentiment: Negative** ❌

## 📊 Dataset

The IMDB movie review dataset is preloaded from Keras datasets:

- 10,000 reviews total
- Balanced: 5k positive, 5k negative
- Preprocessed and tokenized using Keras utilities


## 📚 Technologies Used

- Python
- TensorFlow / Keras
- Streamlit
- NumPy / Pandas
- IMDB Dataset

## 🙌 Author

**Muhammad Umair**  
[https://github.com/Muahammad-Umair)

---

Feel free to ⭐ star the repo and fork it for your own experiments!
