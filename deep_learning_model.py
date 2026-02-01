"""
Deep Learning Model for Fake News Detection using LSTM
"""
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential, load_model
from tensorflow.keras.layers import Embedding, LSTM, Dense, Dropout, Bidirectional
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint
import matplotlib.pyplot as plt
from preprocessing import TextPreprocessor


class LSTMFakeNewsDetector:
    """LSTM-based Fake News Detector"""
    
    def __init__(self, max_words=10000, max_len=200):
        self.max_words = max_words
        self.max_len = max_len
        self.tokenizer = Tokenizer(num_words=max_words)
        self.model = None
        self.preprocessor = TextPreprocessor()
        self.history = None
    
    def load_data(self, filepath, text_column='text', label_column='label'):
        """Load dataset"""
        print("Loading data...")
        df = pd.read_csv(filepath)
        df = df.dropna(subset=[text_column, label_column])
        return df[text_column], df[label_column]
    
    def preprocess_data(self, texts):
        """Preprocess texts"""
        print("Preprocessing texts...")
        return texts.apply(self.preprocessor.preprocess)
    
    def prepare_sequences(self, texts, fit=True):
        """Convert texts to sequences"""
        if fit:
            self.tokenizer.fit_on_texts(texts)
        
        sequences = self.tokenizer.texts_to_sequences(texts)
        padded_sequences = pad_sequences(sequences, maxlen=self.max_len, 
                                        padding='post', truncating='post')
        return padded_sequences
    
    def build_model(self, embedding_dim=128, lstm_units=64):
        """Build LSTM model architecture"""
        print("Building LSTM model...")
        
        self.model = Sequential([
            Embedding(input_dim=self.max_words, 
                     output_dim=embedding_dim, 
                     input_length=self.max_len),
            Bidirectional(LSTM(lstm_units, return_sequences=True)),
            Dropout(0.5),
            Bidirectional(LSTM(lstm_units//2)),
            Dropout(0.5),
            Dense(64, activation='relu'),
            Dropout(0.5),
            Dense(1, activation='sigmoid')
        ])
        
        self.model.compile(
            optimizer='adam',
            loss='binary_crossentropy',
            metrics=['accuracy']
        )
        
        print("\nModel Summary:")
        self.model.summary()
    
    def train(self, X, y, epochs=10, batch_size=32, validation_split=0.2):
        """Train the LSTM model"""
        print("\nTraining model...")
        
        # Split data
        X_train, X_val, y_train, y_val = train_test_split(
            X, y, test_size=validation_split, random_state=42
        )
        
        # Callbacks
        early_stopping = EarlyStopping(
            monitor='val_loss',
            patience=3,
            restore_best_weights=True
        )
        
        checkpoint = ModelCheckpoint(
            'best_lstm_model.h5',
            monitor='val_accuracy',
            save_best_only=True,
            verbose=1
        )
        
        # Train model
        self.history = self.model.fit(
            X_train, y_train,
            epochs=epochs,
            batch_size=batch_size,
            validation_data=(X_val, y_val),
            callbacks=[early_stopping, checkpoint],
            verbose=1
        )
        
        return self.history
    
    def plot_training_history(self, save_path='training_history.png'):
        """Plot training history"""
        if self.history is None:
            print("No training history available!")
            return
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
        
        # Plot accuracy
        ax1.plot(self.history.history['accuracy'], label='Train Accuracy')
        ax1.plot(self.history.history['val_accuracy'], label='Val Accuracy')
        ax1.set_title('Model Accuracy')
        ax1.set_xlabel('Epoch')
        ax1.set_ylabel('Accuracy')
        ax1.legend()
        ax1.grid(True)
        
        # Plot loss
        ax2.plot(self.history.history['loss'], label='Train Loss')
        ax2.plot(self.history.history['val_loss'], label='Val Loss')
        ax2.set_title('Model Loss')
        ax2.set_xlabel('Epoch')
        ax2.set_ylabel('Loss')
        ax2.legend()
        ax2.grid(True)
        
        plt.tight_layout()
        plt.savefig(save_path)
        print(f"\nTraining history saved to {save_path}")
    
    def evaluate(self, X_test, y_test):
        """Evaluate model on test data"""
        print("\nEvaluating model...")
        loss, accuracy = self.model.evaluate(X_test, y_test, verbose=0)
        print(f"Test Loss: {loss:.4f}")
        print(f"Test Accuracy: {accuracy:.4f}")
        return loss, accuracy
    
    def predict(self, text):
        """Predict if a news article is fake or real"""
        # Preprocess
        processed_text = self.preprocessor.preprocess(text)
        
        # Convert to sequence
        sequence = self.tokenizer.texts_to_sequences([processed_text])
        padded_sequence = pad_sequences(sequence, maxlen=self.max_len, 
                                       padding='post', truncating='post')
        
        # Predict
        prediction = self.model.predict(padded_sequence, verbose=0)[0][0]
        
        result = {
            'prediction': 'Real News' if prediction > 0.5 else 'Fake News',
            'confidence': max(prediction, 1-prediction) * 100,
            'real_probability': prediction * 100,
            'fake_probability': (1 - prediction) * 100
        }
        
        return result
    
    def save_model(self, model_path='lstm_fake_news_model.h5'):
        """Save the trained model"""
        self.model.save(model_path)
        print(f"\nModel saved to {model_path}")
    
    def load_trained_model(self, model_path='lstm_fake_news_model.h5'):
        """Load a trained model"""
        self.model = load_model(model_path)
        print(f"Model loaded from {model_path}")


def main():
    """Main training pipeline for LSTM model"""
    # Initialize detector
    detector = LSTMFakeNewsDetector(max_words=10000, max_len=200)
    
    # Load data (using sample data)
    texts, labels = detector.load_data('sample_news_data.csv')
    
    # Preprocess
    processed_texts = detector.preprocess_data(texts)
    
    # Prepare sequences
    X = detector.prepare_sequences(processed_texts, fit=True)
    y = np.array(labels)
    
    # Build model
    detector.build_model(embedding_dim=128, lstm_units=64)
    
    # Train model
    detector.train(X, y, epochs=10, batch_size=32)
    
    # Plot training history
    detector.plot_training_history()
    
    # Save model
    detector.save_model()
    
    # Example prediction
    test_text = "Breaking news: Scientists make groundbreaking discovery in medicine"
    result = detector.predict(test_text)
    
    print("\n" + "="*70)
    print("Example Prediction:")
    print(f"Text: {test_text}")
    print(f"Prediction: {result['prediction']}")
    print(f"Confidence: {result['confidence']:.2f}%")
    print("="*70)


if __name__ == "__main__":
    main()
