"""
Prediction Script for Fake News Detection
"""
import joblib
from preprocessing import TextPreprocessor


class FakeNewsPredictor:
    """Class for making predictions on news articles"""
    
    def __init__(self, model_path='fake_news_model.pkl', 
                 vectorizer_path='tfidf_vectorizer.pkl'):
        """Load trained model and vectorizer"""
        self.model = joblib.load(model_path)
        self.vectorizer = joblib.load(vectorizer_path)
        self.preprocessor = TextPreprocessor()
        print("Model and vectorizer loaded successfully!")
    
    def predict(self, text):
        """Predict if a news article is fake or real"""
        # Preprocess text
        processed_text = self.preprocessor.preprocess(text)
        
        # Vectorize text
        features = self.vectorizer.transform([processed_text])
        
        # Make prediction
        prediction = self.model.predict(features)[0]
        probability = self.model.predict_proba(features)[0]
        
        # Return results
        result = {
            'prediction': 'Real News' if prediction == 1 else 'Fake News',
            'confidence': max(probability) * 100,
            'fake_probability': probability[0] * 100,
            'real_probability': probability[1] * 100
        }
        
        return result
    
    def predict_batch(self, texts):
        """Predict multiple news articles"""
        results = []
        for text in texts:
            result = self.predict(text)
            results.append(result)
        return results


def main():
    """Example usage of the predictor"""
    # Load predictor
    predictor = FakeNewsPredictor()
    
    # Example news articles
    test_articles = [
        "Scientists at Harvard University have published a groundbreaking study on climate change impacts.",
        "You won't believe this one weird trick that doctors hate! Click here now!",
        "The government has announced new infrastructure spending bill passed by Congress.",
        "Aliens have landed in New York City and the government is hiding the truth from everyone!",
        "Research published in Nature journal reveals new treatment for cancer patients."
    ]
    
    print("\n" + "="*70)
    print("FAKE NEWS DETECTION - PREDICTIONS")
    print("="*70)
    
    for i, article in enumerate(test_articles, 1):
        print(f"\nArticle {i}:")
        print(f"Text: {article[:100]}...")
        
        result = predictor.predict(article)
        
        print(f"\nPrediction: {result['prediction']}")
        print(f"Confidence: {result['confidence']:.2f}%")
        print(f"Fake Probability: {result['fake_probability']:.2f}%")
        print(f"Real Probability: {result['real_probability']:.2f}%")
        print("-" * 70)


if __name__ == "__main__":
    main()
