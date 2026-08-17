import sys
sys.path.append("D:/projects/mrc ai/src")

from data_preprocessing import preprocess_data
from utils import load_model
import pandas as pd
import numpy as np


def analyze_errors(model, X_test, y_test, label_encoder, df):
    """
    Perform detailed error analysis on misclassified tickets.
    
    Args:
        model: Trained model
        X_test: Test features
        y_test: Test labels
        label_encoder: Fitted label encoder
        df: Original dataframe with ticket text
    """
    # Make predictions
    y_pred = model.predict(X_test)
    
    # Get predicted class names
    y_test_classes = label_encoder.inverse_transform(y_test)
    y_pred_classes = label_encoder.inverse_transform(y_pred)
    
    # Identify misclassified samples
    misclassified_mask = y_pred != y_test
    misclassified_indices = np.where(misclassified_mask)[0]
    
    print("=" * 60)
    print("ERROR ANALYSIS REPORT")
    print("=" * 60)
    print(f"Total test samples: {len(y_test)}")
    print(f"Misclassified samples: {len(misclassified_indices)}")
    print(f"Accuracy: {(1 - len(misclassified_indices)/len(y_test)) * 100:.2f}%")
    print("=" * 60)
    
    # Create dataframe with predictions
    test_df = pd.DataFrame({
        'ticket': df.iloc[y_test.index]['ticket'].values if hasattr(y_test, 'index') else df['ticket'].values[y_test.index],
        'true_category': y_test_classes,
        'predicted_category': y_pred_classes,
        'is_correct': ~misclassified_mask
    })
    
    # Filter misclassified
    misclassified_df = test_df[~test_df['is_correct']]
    
    print("\nMISCLASSIFIED TICKETS:")
    print("=" * 60)
    
    # Group by true category to see patterns
    for true_cat in label_encoder.classes_:
        cat_misclassified = misclassified_df[misclassified_df['true_category'] == true_cat]
        if len(cat_misclassified) > 0:
            print(f"\nTrue Category: {true_cat} ({len(cat_misclassified)} errors)")
            print("-" * 60)
            
            # Show most common mispredictions for this category
            pred_counts = cat_misclassified['predicted_category'].value_counts()
            print("Most common mispredictions:")
            for pred_cat, count in pred_counts.items():
                print(f"  -> Predicted as: {pred_cat} ({count} times)")
            
            # Show example misclassified tickets
            print("\nExample misclassified tickets:")
            for idx, row in cat_misclassified.head(3).iterrows():
                print(f"  Ticket: \"{row['ticket']}\"")
                print(f"  Predicted as: {row['predicted_category']}")
                print()
    
    # Analyze confusion between specific categories
    print("\n" + "=" * 60)
    print("CONFUSION PATTERNS")
    print("=" * 60)
    
    confusion_pairs = {}
    for idx in misclassified_indices:
        true_cat = y_test_classes[idx]
        pred_cat = y_pred_classes[idx]
        pair = f"{true_cat} -> {pred_cat}"
        confusion_pairs[pair] = confusion_pairs.get(pair, 0) + 1
    
    # Sort by frequency
    sorted_pairs = sorted(confusion_pairs.items(), key=lambda x: x[1], reverse=True)
    
    print("\nMost common confusions:")
    for pair, count in sorted_pairs[:10]:
        print(f"  {pair}: {count} times")
    
    # Analyze ticket length for misclassified vs correctly classified
    print("\n" + "=" * 60)
    print("TICKET LENGTH ANALYSIS")
    print("=" * 60)
    
    test_df['ticket_length'] = test_df['ticket'].apply(len)
    
    correct_avg_length = test_df[test_df['is_correct']]['ticket_length'].mean()
    misclassified_avg_length = test_df[~test_df['is_correct']]['ticket_length'].mean()
    
    print(f"Average length of correctly classified tickets: {correct_avg_length:.2f} chars")
    print(f"Average length of misclassified tickets: {misclassified_avg_length:.2f} chars")
    
    # Save detailed error analysis to CSV
    misclassified_df.to_csv("D:/projects/mrc ai/data/misclassified_tickets.csv", index=False)
    print(f"\nDetailed error analysis saved to: data/misclassified_tickets.csv")
    
    return misclassified_df, confusion_pairs


def main():
    """
    Main function to perform error analysis.
    """
    # Load and preprocess data
    print("Loading and preprocessing data...")
    X_train, X_test, y_train, y_test, vectorizer, label_encoder = preprocess_data(
        "D:/projects/mrc ai/data/tickets.csv"
    )
    
    # Load the trained model
    print("Loading trained model...")
    model = load_model("D:/projects/mrc ai/models/ticket_classifier.pkl")
    
    # Load original dataframe for ticket text
    df = pd.read_csv("D:/projects/mrc ai/data/tickets.csv")
    
    # Perform error analysis
    misclassified_df, confusion_pairs = analyze_errors(
        model, X_test, y_test, label_encoder, df
    )
    
    print("\n" + "=" * 60)
    print("ERROR ANALYSIS COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    main()