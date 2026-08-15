import pickle
import os


def save_model(model, model_path):
    """
    Save a trained model to disk.
    
    Args:
        model: Trained model object
        model_path (str): Path to save the model
    """
    os.makedirs(os.path.dirname(model_path), exist_ok=True)
    with open(model_path, 'wb') as f:
        pickle.dump(model, f)
    print(f"Model saved to {model_path}")


def load_model(model_path):
    """
    Load a trained model from disk.
    
    Args:
        model_path (str): Path to the model file
        
    Returns:
        model: Loaded model object
    """
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
    return model


def ensure_directory(directory_path):
    """
    Ensure a directory exists, create if it doesn't.
    
    Args:
        directory_path (str): Path to the directory
    """
    if not os.path.exists(directory_path):
        os.makedirs(directory_path)
        print(f"Created directory: {directory_path}")
