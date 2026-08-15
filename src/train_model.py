import sys
sys.path.append("D:/projects/mrc ai/src")

from data_preprocessing import preprocess_data, save_preprocessor
from utils import save_model, ensure_directory
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
import time


def train_logistic_regression(X_train, y_train):
    """
    Train a Logistic Regression model.
    
    Args:
        X_train: Training features
        y_train: Training labels
        
    Returns:
        model: Trained Logistic Regression model
    """
    print("Training Logistic Regression...")
    start_time = time.time()
    
    model = LogisticRegression(max_iter=1000, random_state=42)
    model.fit(X_train, y_train)
    
    training_time = time.time() - start_time
    print(f"Logistic Regression training completed in {training_time:.2f} seconds")
    
    return model


def train_naive_bayes(X_train, y_train):
    """
    Train a Multinomial Naive Bayes model.
    
    Args:
        X_train: Training features
        y_train: Training labels
        
    Returns:
        model: Trained Naive Bayes model
    """
    print("Training Multinomial Naive Bayes...")
    start_time = time.time()
    
    model = MultinomialNB()
    model.fit(X_train, y_train)
    
    training_time = time.time() - start_time
    print(f"Naive Bayes training completed in {training_time:.2f} seconds")
    
    return model


def main():
    """
    Main function to train and compare models.
    """
    # Ensure models directory exists
    ensure_directory("D:/projects/mrc ai/models")
    
    # Preprocess data
    print("Preprocessing data...")
    X_train, X_test, y_train, y_test, vectorizer, label_encoder = preprocess_data(
        "D:/projects/mrc ai/data/tickets.csv"
    )
    
    # Save preprocessors
    save_preprocessor(
        vectorizer,
        label_encoder,
        "D:/projects/mrc ai/models/vectorizer.pkl",
        "D:/projects/mrc ai/models/label_encoder.pkl"
    )
    
    # Train both models
    lr_model = train_logistic_regression(X_train, y_train)
    nb_model = train_naive_bayes(X_train, y_train)
    
    # Evaluate both models on training set (initial comparison)
    lr_train_score = lr_model.score(X_train, y_train)
    nb_train_score = nb_model.score(X_train, y_train)
    
    print(f"\nLogistic Regression Training Accuracy: {lr_train_score:.4f}")
    print(f"Naive Bayes Training Accuracy: {nb_train_score:.4f}")
    
    # Evaluate on test set
    lr_test_score = lr_model.score(X_test, y_test)
    nb_test_score = nb_model.score(X_test, y_test)
    
    print(f"\nLogistic Regression Test Accuracy: {lr_test_score:.4f}")
    print(f"Naive Bayes Test Accuracy: {nb_test_score:.4f}")
    
    # Select and save the better model
    if lr_test_score >= nb_test_score:
        print("\nLogistic Regression performed better. Saving as final model.")
        save_model(lr_model, "D:/projects/mrc ai/models/ticket_classifier.pkl")
        best_model = "Logistic Regression"
        best_accuracy = lr_test_score
    else:
        print("\nNaive Bayes performed better. Saving as final model.")
        save_model(nb_model, "D:/projects/mrc ai/models/ticket_classifier.pkl")
        best_model = "Naive Bayes"
        best_accuracy = nb_test_score
    
    print(f"\nBest model: {best_model}")
    print(f"Best test accuracy: {best_accuracy:.4f}")
    
    return best_model, best_accuracy


if __name__ == "__main__":
    best_model, best_accuracy = main()
