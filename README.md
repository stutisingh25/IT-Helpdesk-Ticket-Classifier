# IT Helpdesk Ticket Classifier

A machine learning application that classifies incoming IT support tickets into categories: Network Issue, Password Reset, Hardware Problem, Software Bug, and Access Request.

## Project Structure

```
mrc ai/
├── data/
│   └── tickets.csv              # Dataset with 500 labeled IT support tickets
├── notebooks/
│   └── eda.ipynb                # Exploratory Data Analysis notebook
├── src/
│   ├── data_preprocessing.py    # Text preprocessing and TF-IDF vectorization
│   ├── train_model.py           # Model training (Logistic Regression & Naive Bayes)
│   ├── evaluate_model.py        # Model evaluation and metrics
│   ├── utils.py                 # Utility functions for saving/loading models
│   └── generate_dataset.py      # Synthetic dataset generation
├── models/
│   ├── ticket_classifier.pkl    # Saved trained model
│   ├── vectorizer.pkl           # TF-IDF vectorizer
│   ├── label_encoder.pkl        # Label encoder
│   └── confusion_matrix.png     # Confusion matrix visualization
├── requirements.txt              # Python dependencies
├── README.md                     # Project documentation
└── .gitignore                    # Git ignore rules
```

## Setup Instructions

1. **Create and activate virtual environment:**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Dataset

The dataset contains 500 synthetic IT helpdesk tickets evenly distributed across 5 categories:
- Network Issue (100 tickets)
- Password Reset (100 tickets)
- Hardware Problem (100 tickets)
- Software Bug (100 tickets)
- Access Request (100 tickets)

## Usage

### 1. Generate Dataset (if needed)
```bash
python src/generate_dataset.py
```

### 2. Exploratory Data Analysis
```bash
jupyter notebook notebooks/eda.ipynb
```

### 3. Train Models
```bash
python src/train_model.py
```
This trains both Logistic Regression and Multinomial Naive Bayes models, compares their performance, and saves the better model.

### 4. Evaluate Model
```bash
python src/evaluate_model.py
```
This loads the saved model and displays evaluation metrics including accuracy, precision, recall, F1 score, and confusion matrix.

## Model Performance

**Best Model:** Logistic Regression

**Test Set Metrics:**
- Accuracy: 68.00%
- Precision: 72.14%
- Recall: 68.00%
- F1 Score: 68.51%

**Per-Class Performance:**
- Access Request: 90% precision, 90% recall
- Password Reset: 92% precision, 55% recall
- Hardware Problem: 69% precision, 55% recall
- Network Issue: 64% precision, 70% recall
- Software Bug: 47% precision, 70% recall

## Preprocessing Steps

1. Lowercase conversion
2. Number removal
3. Punctuation removal
4. Extra space removal
5. TF-IDF Vectorization (max_features=5000, ngram_range=(1,2))

## Models Compared

1. **Logistic Regression**
   - Max iterations: 1000
   - Random state: 42
   - Selected as final model

2. **Multinomial Naive Bayes**
   - Default parameters
   - Comparable performance but slightly lower than Logistic Regression

## Dependencies

- pandas==2.2.2
- numpy==1.26.4
- scikit-learn==1.5.1
- matplotlib==3.9.2
- seaborn==0.13.2
- jupyter==1.1.1
- notebook==7.2.1

## Assumptions

1. Dataset is synthetic and may not reflect real-world IT ticket distribution
2. Text preprocessing is basic and could be enhanced with stemming/lemmatization
3. Model performance may improve with more training data
4. TF-IDF parameters were chosen empirically
5. Test set size is 20% of the dataset
5. Categories are assumed to be mutually exclusive

## Future Improvements

- Collect real IT support ticket data
- Implement advanced text preprocessing (stemming, lemmatization)
- Experiment with different vectorization techniques (Word2Vec, BERT)
- Try other classification algorithms (SVM, Random Forest, XGBoost)
- Implement hyperparameter tuning
- Add cross-validation for more robust evaluation
- Deploy as a web service for real-time classification
