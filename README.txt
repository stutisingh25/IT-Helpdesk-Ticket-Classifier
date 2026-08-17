IT HELPDESK TICKET CLASSIFIER - README

PROJECT OVERVIEW
This is an AI-powered machine learning system that automatically categorizes IT support tickets into 5 categories:
- Network Issue (WiFi, VPN, internet problems)
- Password Reset (login issues, account access)
- Hardware Problem (device failures, equipment issues)
- Software Bug (application errors, crashes)
- Access Request (permissions, licenses, system access)

PROJECT STRUCTURE
data/ - Dataset and analysis files
src/ - Source code modules
models/ - Trained models and artifacts
notebooks/ - Jupyter analysis notebooks

SETUP INSTRUCTIONS
1. Navigate to project directory: cd "D:\projects\mrc ai"
2. Create virtual environment: python -m venv venv
3. Activate environment: venv\Scripts\activate (Windows)
4. Install dependencies: pip install -r requirements.txt

USAGE INSTRUCTIONS

Quick Demo:
python demo_script.py

Web UI (Recommended for demonstrations):
python src/simple_ui.py
Then visit: http://127.0.0.1:5000

Command-line Interface:
python src/classify_script.py "Your ticket text here"

Interactive Mode:
python src/classify_script.py

REST API:
python src/api.py
Then visit: http://127.0.0.1:8002/docs for interactive documentation

MODEL TRAINING
Generate Dataset (if needed):
python src/generate_dataset.py

Train Models:
python src/improved_model.py

Evaluate Model:
python src/evaluate_model.py

Error Analysis:
python src/error_analysis.py

MODEL PERFORMANCE
Best Model: Multinomial Naive Bayes
Overall Accuracy: 68.00%
Precision: 72.14%
Recall: 68.00%
F1 Score: 68.51%

Per-Class Performance:
Access Request: 76% precision, 95% recall
Password Reset: 92% precision, 55% recall
Network Issue: 67% precision, 70% recall
Hardware Problem: 77% precision, 50% recall
Software Bug: 48% precision, 70% recall

TECHNICAL DETAILS
Preprocessing: Text cleaning, TF-IDF vectorization (5000 features, bigrams)
Data Split: 80% training, 20% testing with stratification
Algorithms Tested: Logistic Regression, Naive Bayes, SVM, Random Forest
Selection: Based on test accuracy and training time

INTERFACES
1. Command-line Interface (CLI) - Fast technical classification
2. REST API - For integration with ticketing systems
3. Web UI - Beautiful interface for demonstrations

DEPENDENCIES
pandas==2.2.2
numpy==1.26.4
scikit-learn==1.5.1
matplotlib==3.9.2
seaborn==0.13.2
jupyter==1.1.1
notebook==7.2.1
fastapi==0.104.1
uvicorn==0.24.0
pydantic==2.5.0
flask==3.1.3

TROUBLESHOOTING
Import errors: Make sure virtual environment is activated
Model not found: Run python src/improved_model.py to train
Port already in use: Web UI uses port 5000, API uses port 8002

DOCUMENTATION
PDF Report: SHORT_PROJECT_REPORT.pdf
Project PPT Content: PROJECT_PPT_CONTENT.txt
Week 4 PPT Content: WEEK4_PPT_CONTENT.txt
Project Summary: FINAL_PROJECT_SUMMARY.txt

PROJECT COMPLETION
Status: Complete and production-ready
Duration: 4 weeks
Final Accuracy: 68%
Documentation: Comprehensive