import sys
sys.path.append("D:/projects/mrc ai/src")

from data_preprocessing import clean_text, load_preprocessor
from utils import load_model


def classify_ticket(ticket_text):
    """
    Classify a single ticket text.
    
    Args:
        ticket_text (str): The ticket text to classify
        
    Returns:
        dict: Classification results with category and confidence
    """
    try:
        # Load model and preprocessors
        model = load_model("D:/projects/mrc ai/models/ticket_classifier.pkl")
        vectorizer, label_encoder = load_preprocessor(
            "D:/projects/mrc ai/models/vectorizer.pkl",
            "D:/projects/mrc ai/models/label_encoder.pkl"
        )
        
        # Clean the ticket text
        cleaned_ticket = clean_text(ticket_text)
        
        # Vectorize the ticket
        ticket_tfidf = vectorizer.transform([cleaned_ticket])
        
        # Get prediction
        prediction = model.predict(ticket_tfidf)[0]
        predicted_category = label_encoder.inverse_transform([prediction])[0]
        
        # Get prediction probabilities
        probabilities = model.predict_proba(ticket_tfidf)[0]
        
        # Create probability dictionary
        prob_dict = {}
        for i, category in enumerate(label_encoder.classes_):
            prob_dict[category] = float(probabilities[i])
        
        # Get confidence for predicted category
        confidence = prob_dict[predicted_category]
        
        return {
            "ticket": ticket_text,
            "predicted_category": predicted_category,
            "confidence": confidence,
            "all_probabilities": prob_dict
        }
        
    except Exception as e:
        return {
            "error": f"Classification failed: {str(e)}"
        }


def main():
    """
    Interactive command-line interface for ticket classification.
    """
    print("=" * 60)
    print("IT Helpdesk Ticket Classifier - Interactive Mode")
    print("=" * 60)
    print("Enter ticket text to classify (or 'quit' to exit)")
    print("-" * 60)
    
    while True:
        # Get user input
        ticket_text = input("\nEnter ticket text: ").strip()
        
        # Check for exit command
        if ticket_text.lower() in ['quit', 'exit', 'q']:
            print("Exiting classifier...")
            break
        
        # Skip empty input
        if not ticket_text:
            print("Please enter a ticket text.")
            continue
        
        # Classify the ticket
        result = classify_ticket(ticket_text)
        
        # Display results
        if "error" in result:
            print(f"Error: {result['error']}")
        else:
            print("\n" + "=" * 60)
            print("CLASSIFICATION RESULT")
            print("=" * 60)
            print(f"Ticket: \"{result['ticket']}\"")
            print(f"Predicted Category: {result['predicted_category']}")
            print(f"Confidence: {result['confidence']:.2%}")
            print("\nAll Probabilities:")
            for category, prob in sorted(result['all_probabilities'].items(), 
                                        key=lambda x: x[1], reverse=True):
                print(f"  {category}: {prob:.2%}")
            print("=" * 60)


if __name__ == "__main__":
    # Check if ticket text is provided as command line argument
    if len(sys.argv) > 1:
        ticket_text = " ".join(sys.argv[1:])
        result = classify_ticket(ticket_text)
        
        if "error" in result:
            print(f"Error: {result['error']}")
        else:
            print(f"Ticket: {result['ticket']}")
            print(f"Predicted Category: {result['predicted_category']}")
            print(f"Confidence: {result['confidence']:.2%}")
    else:
        # Run interactive mode
        main()