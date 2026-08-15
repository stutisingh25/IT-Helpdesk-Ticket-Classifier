import pandas as pd
import re
import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
import pickle


def clean_text(text):
    """
    Clean text by applying various preprocessing steps.
    
    Args:
        text (str): Input text to clean
        
    Returns:
        str: Cleaned text
    """
    # Convert to lowercase
    text = text.lower()
    
    # Remove numbers
    text = re.sub(r'\d+', '', text)
    
    # Remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))
    
    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text


def preprocess_data(data_path, test_size=0.2, random_state=42):
    """
    Load and preprocess the dataset.
    
    Args:
        data_path (str): Path to the CSV file
        test_size (float): Proportion of data for testing
        random_state (int): Random seed for reproducibility
        
    Returns:
        tuple: (X_train_tfidf, X_test_tfidf, y_train, y_test, vectorizer, label_encoder)
    """
    # Load dataset
    df = pd.read_csv(data_path)
    
    # Clean text
    df['cleaned_ticket'] = df['ticket'].apply(clean_text)
    
    # Encode labels
    from sklearn.preprocessing import LabelEncoder
    label_encoder = LabelEncoder()
    df['category_encoded'] = label_encoder.fit_transform(df['category'])
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        df['cleaned_ticket'],
        df['category_encoded'],
        test_size=test_size,
        random_state=random_state,
        stratify=df['category_encoded']
    )
    
    # TF-IDF Vectorization
    vectorizer = TfidfVectorizer(max_features=5000, ngram_range=(1, 2))
    X_train_tfidf = vectorizer.fit_transform(X_train)
    X_test_tfidf = vectorizer.transform(X_test)
    
    return X_train_tfidf, X_test_tfidf, y_train, y_test, vectorizer, label_encoder


def save_preprocessor(vectorizer, label_encoder, vectorizer_path, encoder_path):
    """
    Save the vectorizer and label encoder for later use.
    
    Args:
        vectorizer: Fitted TF-IDF vectorizer
        label_encoder: Fitted label encoder
        vectorizer_path (str): Path to save vectorizer
        encoder_path (str): Path to save label encoder
    """
    with open(vectorizer_path, 'wb') as f:
        pickle.dump(vectorizer, f)
    
    with open(encoder_path, 'wb') as f:
        pickle.dump(label_encoder, f)


def load_preprocessor(vectorizer_path, encoder_path):
    """
    Load the vectorizer and label encoder.
    
    Args:
        vectorizer_path (str): Path to vectorizer file
        encoder_path (str): Path to label encoder file
        
    Returns:
        tuple: (vectorizer, label_encoder)
    """
    with open(vectorizer_path, 'rb') as f:
        vectorizer = pickle.load(f)
    
    with open(encoder_path, 'rb') as f:
        label_encoder = pickle.load(f)
    
    return vectorizer, label_encoder


if __name__ == "__main__":
    # Test preprocessing
    X_train, X_test, y_train, y_test, vectorizer, label_encoder = preprocess_data(
        "D:/projects/mrc ai/data/tickets.csv"
    )
    
    print(f"Training set shape: {X_train.shape}")
    print(f"Test set shape: {X_test.shape}")
    print(f"Classes: {label_encoder.classes_}")
    
    # Save preprocessors
    save_preprocessor(
        vectorizer,
        label_encoder,
        "D:/projects/mrc ai/models/vectorizer.pkl",
        "D:/projects/mrc ai/models/label_encoder.pkl"
    )
    print("Preprocessors saved successfully.")
