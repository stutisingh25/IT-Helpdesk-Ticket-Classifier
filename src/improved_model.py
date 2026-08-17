import sys
sys.path.append("D:/projects/mrc ai/src")

from data_preprocessing import preprocess_data, save_preprocessor
from utils import save_model, ensure_directory
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV, cross_val_score
from sklearn.metrics import accuracy_score, classification_report
import numpy as np
import time


def train_logistic_regression_improved(X_train, y_train):
    """
    Train Logistic Regression with hyperparameter tuning.
    """
    print("Training Logistic Regression with hyperparameter tuning...")
    start_time = time.time()
    
    # Define parameter grid
    param_grid = {
        'C': [0.1, 1, 10, 100],
        'penalty': ['l2'],
        'solver': ['liblinear', 'lbfgs'],
        'max_iter': [1000]
    }
    
    # Grid search with cross-validation
    grid_search = GridSearchCV(
        LogisticRegression(random_state=42),
        param_grid,
        cv=5,
        scoring='accuracy',
        n_jobs=-1,
        verbose=1
    )
    
    grid_search.fit(X_train, y_train)
    
    training_time = time.time() - start_time
    print(f"Best parameters: {grid_search.best_params_}")
    print(f"Best cross-validation score: {grid_search.best_score_:.4f}")
    print(f"Training completed in {training_time:.2f} seconds")
    
    return grid_search.best_estimator_, grid_search.best_score_


def train_svm(X_train, y_train):
    """
    Train Linear SVM with hyperparameter tuning.
    """
    print("Training Linear SVM with hyperparameter tuning...")
    start_time = time.time()
    
    # Define parameter grid
    param_grid = {
        'C': [0.1, 1, 10, 100],
        'penalty': ['l2'],
        'loss': ['hinge', 'squared_hinge'],
        'max_iter': [1000]
    }
    
    # Grid search with cross-validation
    grid_search = GridSearchCV(
        LinearSVC(random_state=42),
        param_grid,
        cv=5,
        scoring='accuracy',
        n_jobs=-1,
        verbose=1
    )
    
    grid_search.fit(X_train, y_train)
    
    training_time = time.time() - start_time
    print(f"Best parameters: {grid_search.best_params_}")
    print(f"Best cross-validation score: {grid_search.best_score_:.4f}")
    print(f"Training completed in {training_time:.2f} seconds")
    
    return grid_search.best_estimator_, grid_search.best_score_


def train_random_forest(X_train, y_train):
    """
    Train Random Forest with hyperparameter tuning.
    """
    print("Training Random Forest with hyperparameter tuning...")
    start_time = time.time()
    
    # Define parameter grid
    param_grid = {
        'n_estimators': [50, 100, 200],
        'max_depth': [None, 10, 20],
        'min_samples_split': [2, 5, 10],
        'random_state': [42]
    }
    
    # Grid search with cross-validation
    grid_search = GridSearchCV(
        RandomForestClassifier(),
        param_grid,
        cv=5,
        scoring='accuracy',
        n_jobs=-1,
        verbose=1
    )
    
    grid_search.fit(X_train, y_train)
    
    training_time = time.time() - start_time
    print(f"Best parameters: {grid_search.best_params_}")
    print(f"Best cross-validation score: {grid_search.best_score_:.4f}")
    print(f"Training completed in {training_time:.2f} seconds")
    
    return grid_search.best_estimator_, grid_search.best_score_


def train_naive_bayes(X_train, y_train):
    """
    Train Multinomial Naive Bayes with hyperparameter tuning.
    """
    print("Training Multinomial Naive Bayes with hyperparameter tuning...")
    start_time = time.time()
    
    # Define parameter grid
    param_grid = {
        'alpha': [0.1, 0.5, 1.0, 2.0],
        'fit_prior': [True, False]
    }
    
    # Grid search with cross-validation
    grid_search = GridSearchCV(
        MultinomialNB(),
        param_grid,
        cv=5,
        scoring='accuracy',
        n_jobs=-1,
        verbose=1
    )
    
    grid_search.fit(X_train, y_train)
    
    training_time = time.time() - start_time
    print(f"Best parameters: {grid_search.best_params_}")
    print(f"Best cross-validation score: {grid_search.best_score_:.4f}")
    print(f"Training completed in {training_time:.2f} seconds")
    
    return grid_search.best_estimator_, grid_search.best_score_


def evaluate_model_cv(model, X_train, y_train, model_name):
    """
    Evaluate model using cross-validation.
    """
    cv_scores = cross_val_score(model, X_train, y_train, cv=5, scoring='accuracy')
    print(f"\n{model_name} Cross-Validation Results:")
    print(f"CV Scores: {cv_scores}")
    print(f"Mean CV Score: {cv_scores.mean():.4f} (+/- {cv_scores.std() * 2:.4f})")
    return cv_scores.mean()


def main():
    """
    Main function to train and compare multiple models with hyperparameter tuning.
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
    
    print("\n" + "=" * 60)
    print("TRAINING MULTIPLE MODELS WITH HYPERPARAMETER TUNING")
    print("=" * 60)
    
    # Train all models with hyperparameter tuning
    models = {}
    
    # Logistic Regression
    lr_model, lr_cv_score = train_logistic_regression_improved(X_train, y_train)
    models['Logistic Regression'] = (lr_model, lr_cv_score)
    
    # Naive Bayes
    nb_model, nb_cv_score = train_naive_bayes(X_train, y_train)
    models['Naive Bayes'] = (nb_model, nb_cv_score)
    
    # SVM
    svm_model, svm_cv_score = train_svm(X_train, y_train)
    models['SVM'] = (svm_model, svm_cv_score)
    
    # Random Forest
    rf_model, rf_cv_score = train_random_forest(X_train, y_train)
    models['Random Forest'] = (rf_model, rf_cv_score)
    
    # Compare models on test set
    print("\n" + "=" * 60)
    print("MODEL COMPARISON ON TEST SET")
    print("=" * 60)
    
    test_scores = {}
    for model_name, (model, cv_score) in models.items():
        test_score = model.score(X_test, y_test)
        test_scores[model_name] = test_score
        print(f"{model_name}:")
        print(f"  CV Score: {cv_score:.4f}")
        print(f"  Test Score: {test_score:.4f}")
    
    # Select best model
    best_model_name = max(test_scores, key=test_scores.get)
    best_model = models[best_model_name][0]
    best_score = test_scores[best_model_name]
    
    print("\n" + "=" * 60)
    print(f"BEST MODEL: {best_model_name}")
    print(f"Best Test Accuracy: {best_score:.4f}")
    print("=" * 60)
    
    # Save best model
    save_model(best_model, "D:/projects/mrc ai/models/ticket_classifier.pkl")
    
    # Detailed evaluation of best model
    print("\nDetailed Classification Report for Best Model:")
    y_pred = best_model.predict(X_test)
    print(classification_report(y_test, y_pred, target_names=label_encoder.classes_))
    
    return best_model_name, best_score


if __name__ == "__main__":
    best_model, best_accuracy = main()