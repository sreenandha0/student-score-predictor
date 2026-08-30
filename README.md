# Student Score Predictor

A Machine Learning web application that predicts whether a student is likely to **PASS or FAIL** based on academic information.

The application uses a **Logistic Regression classification model** and provides a predicted result, model confidence, and personalized improvement suggestions.

## Live Demo

[Open the Student Score Predictor](https://academic-outcome-predictor.streamlit.app/)

## Features

- Predicts whether a student is likely to PASS or FAIL
- Uses Study Hours as an input feature
- Uses Attendance Percentage as an input feature
- Uses Previous Score as an input feature
- Displays model confidence
- Provides personalized improvement suggestions
- Simple and user-friendly Streamlit interface
- Responsive and modern user interface

## Machine Learning Models Evaluated

The following classification algorithms were evaluated:

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier

### Model Evaluation

The models were evaluated using:

- Train-Test Split
- Accuracy Score
- Classification Report
- Confusion Matrix
- 5-Fold Cross-Validation

| Model | Test Accuracy | Average Cross-Validation Accuracy |
|---|---:|---:|
| Logistic Regression | 100% | 85% |
| Decision Tree | 100% | 85% |
| Random Forest | 100% | 85% |

All three models achieved the same performance on the available dataset.

**Logistic Regression was selected as the final model because it is simple, interpretable, and suitable for this binary classification problem.**

## Input Features

| Feature | Description |
|---|---|
| Study Hours | Number of hours spent studying |
| Attendance | Student attendance percentage |
| Previous Score | Previous academic score |

## Output

The application predicts:

- PASS
- FAIL

It also displays the model's confidence level and provides improvement suggestions based on the entered student information.

## How It Works

```text
Student Details
      ↓
Study Hours
Attendance
Previous Score
      ↓
Logistic Regression Model
      ↓
PASS / FAIL Prediction
      ↓
Model Confidence
      ↓
Improvement Suggestions
