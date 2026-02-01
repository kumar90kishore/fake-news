# How to Run Fake News Detection Project

## Model Information
- **Training Data:** 102,134 articles (50K real + 52K fake)
- **Accuracy:** 97.6%
- **Algorithm:** Logistic Regression with TF-IDF features

## Quick Start

### 1. Activate Virtual Environment (if not already active)
```bash
.venv\Scripts\Activate.ps1
```

### 2. Run the Web Application
```bash
C:/FakeNewsDetection/.venv/Scripts/python.exe -m streamlit run app.py
```

### 3. Open Browser
Navigate to: http://localhost:8501

## Testing Examples

### Example 1: Real News
```
Reuters - The Federal Reserve announced interest rate policy changes following economic review. Officials stated the decision was based on current inflation data and employment figures from the Bureau of Labor Statistics.
```
**Expected Result:** ✅ Real News (90-95% confidence)

### Example 2: Fake News  
```
BREAKING: Doctors HATE This Woman! She Discovered ONE WEIRD TRICK That Cures All Diseases! Big Pharma Doesn't Want You To Know! Click Now Before It's Deleted Forever!
```
**Expected Result:** ❌ Fake News (99%+ confidence)

### Example 3: Real News
```
New York Times - Apple Inc. reported quarterly earnings that exceeded Wall Street expectations. The technology giant posted revenue of $123.9 billion for the fiscal first quarter, up 11% from a year earlier.
```
**Expected Result:** ✅ Real News (95-99% confidence)

### Example 4: Fake News
```
EXPOSED: Government Admits UFOs Are REAL and Aliens Walk Among Us! Deep State Conspiracy Revealed! Wake Up Sheeple! Mainstream Media Won't Report This! Share Before It's Banned!
```
**Expected Result:** ❌ Fake News (99%+ confidence)

## Troubleshooting

### If predictions seem wrong:
1. Make sure you trained the model: `C:/FakeNewsDetection/.venv/Scripts/python.exe train_model.py`
2. Check that files exist: `fake_news_model.pkl` and `tfidf_vectorizer.pkl`
3. Restart the Streamlit app completely
4. Clear browser cache and refresh

### Test model from command line:
```bash
C:/FakeNewsDetection/.venv/Scripts/python.exe test_app_logic.py
```

## Key Points

- Model trained on **102,134 articles** from WELFake dataset + synthetic data
- Real news sources: Reuters, NY Times, AP, BBC, etc.
- Fake news: Sensational headlines, conspiracy theories, clickbait
- Model achieves **97.6% accuracy** on test set

## Files
- `fake_news_model.pkl` - Trained Logistic Regression model
- `tfidf_vectorizer.pkl` - TF-IDF vectorizer (10,000 features)
- `comprehensive_dataset.csv` - Training dataset (102K articles)
- `app.py` - Streamlit web interface
- `train_model.py` - Training script
