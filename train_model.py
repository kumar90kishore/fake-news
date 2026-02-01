"""
Main Training Script for Fake News Detection Models
"""
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns
import joblib
from preprocessing import TextPreprocessor

class FakeNewsDetector:
    """Fake News Detection Model Trainer"""
    
    def __init__(self):
        self.preprocessor = TextPreprocessor()
        # Improved TF-IDF with better parameters
        self.vectorizer = TfidfVectorizer(
            max_features=10000,  # More features
            ngram_range=(1, 3),  # Include trigrams
            min_df=2,  # Minimum document frequency
            max_df=0.95,  # Maximum document frequency
            sublinear_tf=True  # Use sublinear term frequency scaling
        )
        self.models = {
            'logistic_regression': LogisticRegression(max_iter=2000, random_state=42, C=1.0),
            'random_forest': RandomForestClassifier(n_estimators=200, max_depth=100, random_state=42),
            'naive_bayes': MultinomialNB(alpha=0.1)
        }
        self.best_model = None
        self.best_model_name = None
        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None
    
    def load_data(self, filepath, text_column='text', label_column='label'):
        """Load and preprocess dataset"""
        print("Loading data...")
        df = pd.read_csv(filepath)
        
        # Handle missing values
        df = df.dropna(subset=[text_column, label_column])
        
        print(f"Dataset shape: {df.shape}")
        print(f"Label distribution:\n{df[label_column].value_counts()}")
        
        return df[text_column], df[label_column]
    
    def preprocess_data(self, texts):
        """Preprocess text data"""
        print("Preprocessing texts...")
        processed_texts = texts.apply(self.preprocessor.preprocess)
        return processed_texts
    
    def prepare_features(self, texts, fit=True):
        """Convert texts to TF-IDF features"""
        if fit:
            print("Fitting TF-IDF vectorizer...")
            features = self.vectorizer.fit_transform(texts)
        else:
            features = self.vectorizer.transform(texts)
        return features
    
    def train_models(self, X, y, test_size=0.2):
        """Train multiple models and select the best one"""
        print("\nSplitting data...")
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            X, y, test_size=test_size, random_state=42, stratify=y
        )
        
        best_accuracy = 0
        results = {}
        
        for model_name, model in self.models.items():
            print(f"\n{'='*50}")
            print(f"Training {model_name}...")
            print(f"{'='*50}")
            
            # Train model
            model.fit(self.X_train, self.y_train)
            
            # Make predictions
            y_pred = model.predict(self.X_test)
            
            # Calculate accuracy
            accuracy = accuracy_score(self.y_test, y_pred)
            results[model_name] = accuracy
            
            print(f"\nAccuracy: {accuracy:.4f}")
            print("\nClassification Report:")
            print(classification_report(self.y_test, y_pred))
            
            # Select best model
            if accuracy > best_accuracy:
                best_accuracy = accuracy
                self.best_model = model
                self.best_model_name = model_name
        
        print(f"\n{'='*50}")
        print(f"Best Model: {self.best_model_name} with accuracy: {best_accuracy:.4f}")
        print(f"{'='*50}")
        
        return results
    
    def plot_confusion_matrix(self, save_path='confusion_matrix.png'):
        """Plot confusion matrix for best model"""
        y_pred = self.best_model.predict(self.X_test)
        cm = confusion_matrix(self.y_test, y_pred)
        
        plt.figure(figsize=(8, 6))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                    xticklabels=['Fake', 'Real'], 
                    yticklabels=['Fake', 'Real'])
        plt.xlabel('Predicted')
        plt.ylabel('Actual')
        plt.title(f'Confusion Matrix - {self.best_model_name}')
        plt.tight_layout()
        plt.savefig(save_path)
        print(f"\nConfusion matrix saved to {save_path}")
    
    def save_model(self, model_path='fake_news_model.pkl', 
                   vectorizer_path='tfidf_vectorizer.pkl'):
        """Save trained model and vectorizer"""
        joblib.dump(self.best_model, model_path)
        joblib.dump(self.vectorizer, vectorizer_path)
        print(f"\nModel saved to {model_path}")
        print(f"Vectorizer saved to {vectorizer_path}")


def download_kaggle_dataset():
    """Download fake news dataset from Kaggle or use backup method"""
    import os
    import urllib.request
    import zipfile
    
    # Check if data already exists
    if os.path.exists('WELFake_Dataset.csv'):
        print("Dataset already exists!")
        return 'WELFake_Dataset.csv'
    
    print("Downloading WELFake dataset...")
    try:
        # WELFake dataset URL (publicly available)
        url = "https://zenodo.org/record/4561253/files/WELFake_Dataset.csv"
        urllib.request.urlretrieve(url, 'WELFake_Dataset.csv')
        print("Dataset downloaded successfully!")
        return 'WELFake_Dataset.csv'
    except Exception as e:
        print(f"Could not download dataset: {e}")
        print("Creating larger sample dataset as fallback...")
        
        # Create a more realistic sample dataset
        fake_news_samples = [
            "BREAKING: Miracle cure for all diseases discovered by local doctor!",
            "You won't believe what this celebrity did! Doctors hate this trick!",
            "Government hiding the truth about aliens! Click to learn more!",
            "This one weird trick will make you rich overnight!",
            "Scientists baffled by this simple weight loss method!",
            "SHOCKING: Celebrity spotted doing the unthinkable!",
            "The truth they don't want you to know about vaccines!",
            "Make thousands from home with this simple trick!",
            "Aliens landed in New York! Government covering it up!",
            "This mom discovered one weird trick and doctors are furious!"
        ] * 200
        
        real_news_samples = [
            "The Federal Reserve announced interest rate changes following economic indicators showing steady growth.",
            "Researchers at MIT published findings on renewable energy efficiency in peer-reviewed journal.",
            "Congressional committee holds hearing on infrastructure spending bill proposals.",
            "Weather service issues flood warning for coastal regions following heavy rainfall.",
            "Company reports quarterly earnings beat analyst expectations by modest margin.",
            "Supreme Court hears arguments in case regarding digital privacy rights.",
            "Study from Johns Hopkins shows correlation between diet and heart health outcomes.",
            "City council approves budget allocation for public transportation improvements.",
            "Scientists observe distant galaxy formation using advanced telescope technology.",
            "Department of Education releases new guidelines for remote learning programs."
        ] * 200
        
        all_texts = fake_news_samples + real_news_samples
        all_labels = [0] * len(fake_news_samples) + [1] * len(real_news_samples)
        
        df = pd.DataFrame({'text': all_texts, 'label': all_labels})
        df = df.sample(frac=1, random_state=42).reset_index(drop=True)  # Shuffle
        df.to_csv('sample_news_data.csv', index=False)
        print(f"Created fallback dataset with {len(df)} samples")
        return 'sample_news_data.csv'


def main():
    """Main training pipeline"""
    # Initialize detector
    detector = FakeNewsDetector()
    
    # Load comprehensive dataset
    print("Loading comprehensive dataset...")
    df = pd.read_csv('comprehensive_dataset.csv')
    
    texts = df['combined_text']
    labels = df['final_label']  # 0=Fake, 1=Real
    
    print(f"\n{'='*60}")
    print(f"DATASET LOADED")
    print(f"{'='*60}")
    print(f"Total articles: {len(texts):,}")
    print(f"Real news (label=1): {sum(labels==1):,} articles")
    print(f"Fake news (label=0): {sum(labels==0):,} articles")
    print(f"{'='*60}\n")
    
    # Preprocess texts
    processed_texts = detector.preprocess_data(texts)
    
    # Prepare features
    X = detector.prepare_features(processed_texts)
    
    # Train models
    results = detector.train_models(X, labels)
    
    # Plot confusion matrix
    detector.plot_confusion_matrix()
    
    # Save model
    detector.save_model()
    
    print("\n" + "="*50)
    print("Training completed successfully!")
    print("="*50)


if __name__ == "__main__":
    main()
