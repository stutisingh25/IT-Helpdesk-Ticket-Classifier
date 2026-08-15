import sys
sys.path.append("D:/projects/mrc ai/src")

from data_preprocessing import preprocess_data
from utils import load_model
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, 
    f1_score, confusion_matrix, classification_report
)
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd


def evaluate_model(model, X_test, y_test, label_encoder):
    """
    Evaluate a trained model and print metrics.
    
    Args:
        model: Trained model
        X_test: Test features
        y_test: Test labels
        label_encoder: Fitted label encoder
    """
    # Make predictions
    y_pred = model.predict(X_test)
    
    # Calculate metrics
    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred, average='weighted')
    recall = recall_score(y_test, y_pred, average='weighted')
    f1 = f1_score(y_test, y_pred, average='weighted')
    
    # Print metrics
    print("=" * 50)
    print("MODEL EVALUATION METRICS")
    print("=" * 50)
    print(f"Accuracy:  {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    print(f"F1 Score:  {f1:.4f}")
    print("=" * 50)
    
    # Print classification report
    print("\nCLASSIFICATION REPORT")
    print("=" * 50)
    print(classification_report(y_test, y_pred, target_names=label_encoder.classes_))
    
    # Print confusion matrix
    print("\nCONFUSION MATRIX")
    print("=" * 50)
    cm = confusion_matrix(y_test, y_pred)
    cm_df = pd.DataFrame(cm, index=label_encoder.classes_, columns=label_encoder.classes_)
    print(cm_df)
    
    # Plot confusion matrix
    plt.figure(figsize=(10, 8))
    sns.heatmap(cm_df, annot=True, fmt='d', cmap='Blues', cbar=True)
    plt.title('Confusion Matrix')
    plt.ylabel('True Label')
    plt.xlabel('Predicted Label')
    plt.tight_layout()
    plt.savefig('D:/projects/mrc ai/models/confusion_matrix.png')
    print("\nConfusion matrix plot saved to models/confusion_matrix.png")
    
    return accuracy, precision, recall, f1


def main():
    """
    Main function to evaluate the saved model.
    """
    # Load and preprocess data
    print("Loading and preprocessing data...")
    X_train, X_test, y_train, y_test, vectorizer, label_encoder = preprocess_data(
        "D:/projects/mrc ai/data/tickets.csv"
    )
    
    # Load the trained model
    print("Loading trained model...")
    model = load_model("D:/projects/mrc ai/models/ticket_classifier.pkl")
    
    # Evaluate the model
    accuracy, precision, recall, f1 = evaluate_model(model, X_test, y_test, label_encoder)
    
    print("\n" + "=" * 50)
    print("EVALUATION COMPLETE")
    print("=" * 50)
    print(f"Final Model Accuracy: {accuracy:.4f}")
    print(f"Final Model Precision: {precision:.4f}")
    print(f"Final Model Recall: {recall:.4f}")
    print(f"Final Model F1 Score: {f1:.4f}")


if __name__ == "__main__":
    main()
