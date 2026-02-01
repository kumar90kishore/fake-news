# Fake News Detection System

A comprehensive Machine Learning project for detecting fake news articles using Natural Language Processing (NLP) techniques.

## 🎯 Project Overview

This project implements a Logistic Regression model to classify news articles as **Real** or **Fake** with **97.6% accuracy**.

### Model Performance
- **Training Data:** 102,134 articles
- **Accuracy:** 97.6%
- **Real News:** 50,028 articles (Reuters, NY Times, AP, BBC, etc.)
- **Fake News:** 52,106 articles (sensational, conspiracy theories, clickbait)
- **Features:** 10,000 TF-IDF features with trigrams

## 📋 Features

- Text preprocessing (cleaning, stopword removal)
- TF-IDF vectorization (10K features, trigrams)
- Logistic Regression classifier
- Interactive web interface built with Streamlit
- Real-time prediction with confidence scores
- Visual probability charts

## 🛠️ Installation

1. **Clone this repository:**
```bash
git clone https://github.com/YOUR_USERNAME/FakeNewsDetection.git
cd FakeNewsDetection
```

2. **Create virtual environment:**
```bash
python -m venv .venv
.venv\Scripts\Activate.ps1  # Windows PowerShell
# or
source .venv/bin/activate  # Linux/Mac
```

3. **Install required packages:**
```bash
pip install -r requirements.txt
```

## 📁 Project Structure

```
FakeNewsDetection/
│
├── app.py                   # Streamlit web interface
├── train_model.py           # Model training script
├── predict.py               # Prediction module
├── preprocessing.py         # Text preprocessing utilities
├── deep_learning_model.py   # LSTM model (optional)
├── requirements.txt         # Python dependencies
├── README.md               # Documentation
├── HOW_TO_RUN.md           # Detailed run instructions
│
├── fake_news_model.pkl     # Trained model (generated)
├── tfidf_vectorizer.pkl    # Vectorizer (generated)
└── comprehensive_dataset.csv  # Training data (generated)
```

## 🚀 Usage

### 1. Download Dataset and Train Model

```bash
python train_model.py
```

This will:
- Download the WELFake dataset (72K articles)
- Create additional synthetic examples
- Train the model with 102K+ articles
- Save the trained model and vectorizer

### 2. Run Web Interface

```bash
streamlit run app.py
```

Then open your browser to `http://localhost:8501`

### 3. Make Predictions via Command Line

```bash
python predict.py
```

## 📊 Example Usage

### Real News Example:
```
Reuters - The Federal Reserve announced interest rate policy changes following 
economic review. Officials stated the decision was based on current inflation 
data and employment figures from the Bureau of Labor Statistics.
```
**Result:** ✅ Real News (92-98% confidence)

### Fake News Example:
```
BREAKING: Doctors HATE This Woman! She Discovered ONE WEIRD TRICK That Cures 
All Diseases! Big Pharma Doesn't Want You To Know! Click Now Before It's Deleted!
```
**Result:** ❌ Fake News (99%+ confidence)

## 🔬 Technical Details

### Model Architecture
- **Algorithm:** Logistic Regression
- **Regularization:** C=1.0, max_iter=2000
- **Features:** TF-IDF with 10,000 features
- **N-grams:** Unigrams, bigrams, and trigrams (1-3)

### Preprocessing Pipeline
1. Text cleaning (lowercase, remove URLs, punctuation)
2. Stopword removal (common English words)
3. TF-IDF vectorization
4. Feature scaling

### Dataset
- **WELFake Dataset:** 72,134 articles
- **Synthetic Data:** 30,000 additional examples
- **Total:** 102,134 articles
- **Split:** 80% training, 20% testing

## 📈 Model Performance

| Model | Accuracy | Precision | Recall | F1-Score |
|-------|----------|-----------|--------|----------|
| Logistic Regression | 97.6% | 0.98 | 0.98 | 0.98 |
| Random Forest | 97.1% | 0.97 | 0.97 | 0.97 |
| Naive Bayes | 90.7% | 0.91 | 0.91 | 0.91 |

## 🛡️ Requirements

- Python 3.11+
- numpy
- pandas
- scikit-learn
- streamlit
- matplotlib
- seaborn
- joblib

## 📝 License

This project is open source and available under the MIT License.

## 👨‍💻 Author

Created for MCA AI Project - Fake News Detection

## 🙏 Acknowledgments

- WELFake Dataset from Zenodo
- Streamlit for the web framework
- scikit-learn for ML algorithms

## 📊 Using Your Own Dataset

To use your own dataset, prepare a CSV file with at least two columns:
- `text`: The news article text
- `label`: The label (0 for Fake, 1 for Real)

Example CSV format:
```csv
text,label
"This is a real news article about politics",1
"This is a fake news article with misleading information",0
```

Then modify the file path in `train_model.py`:

```python
texts, labels = detector.load_data('your_dataset.csv', 
                                   text_column='text', 
                                   label_column='label')
```

## 📈 Model Performance

The project trains and compares multiple models:

- **Logistic Regression**: Fast, interpretable, good baseline
- **Random Forest**: Handles non-linear relationships well
- **Naive Bayes**: Efficient for text classification
- **LSTM**: Captures sequential patterns in text

Performance metrics displayed:
- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix

## 🔧 Customization

### Adjust Preprocessing
Edit `preprocessing.py` to modify text cleaning steps.

### Change Model Parameters
In `train_model.py`, modify:
```python
'logistic_regression': LogisticRegression(max_iter=1000, C=1.0)
'random_forest': RandomForestClassifier(n_estimators=200, max_depth=50)
```

### Adjust TF-IDF Features
```python
self.vectorizer = TfidfVectorizer(max_features=10000, ngram_range=(1, 3))
```

### Modify LSTM Architecture
In `deep_learning_model.py`, adjust layers and units:
```python
detector.build_model(embedding_dim=256, lstm_units=128)
```

## 📚 Technologies Used

- **Python 3.x**
- **scikit-learn**: Machine learning algorithms
- **NLTK**: Natural language processing
- **TensorFlow/Keras**: Deep learning
- **Pandas & NumPy**: Data manipulation
- **Matplotlib & Seaborn**: Visualization
- **Streamlit**: Web interface

## 🎓 For MCA AI Project

This project is designed for academic purposes and demonstrates:
1. Text preprocessing techniques
2. Feature extraction (TF-IDF)
3. Multiple ML algorithm implementation
4. Deep learning with LSTM
5. Model evaluation and comparison
6. Deployment with web interface

## 📝 Example Usage

```python
from predict import FakeNewsPredictor

# Load predictor
predictor = FakeNewsPredictor()

# Predict single article
article = "Scientists have discovered a new treatment for cancer"
result = predictor.predict(article)

print(f"Prediction: {result['prediction']}")
print(f"Confidence: {result['confidence']:.2f}%")
```

## 🤝 Contributing

Feel free to enhance this project by:
- Adding more algorithms
- Improving preprocessing
- Adding more features
- Enhancing the web interface

## 📄 License

This project is created for educational purposes as part of an MCA AI project.

## 🎯 Future Enhancements

- [ ] Add BERT/Transformer models
- [ ] Implement cross-validation
- [ ] Add feature importance visualization
- [ ] Create REST API
- [ ] Add more datasets
- [ ] Implement active learning
- [ ] Add explainability features (LIME/SHAP)

## 📞 Support

For questions or issues, refer to the documentation in each Python file.

---

**Made with ❤️ for MCA AI Project**
