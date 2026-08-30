# Student Score Predictor

A Machine Learning web application that predicts whether a student is likely to **PASS or FAIL** based on academic information.

The application uses a **Logistic Regression model** and provides both the predicted result and the model's confidence level.

## Features

* Predicts PASS or FAIL
* Uses Study Hours
* Uses Attendance Percentage
* Uses Previous Score
* Displays model confidence
* Simple and user-friendly Streamlit interface
* Modern user interface

## Machine Learning Model

The project uses:

* Logistic Regression
* Train-Test Split
* Classification
* Prediction Probability

### Input Features

| Feature        | Description                    |
| -------------- | ------------------------------ |
| Study Hours    | Number of hours spent studying |
| Attendance     | Student attendance percentage  |
| Previous Score | Previous academic score        |

### Output

* PASS
* FAIL

## Technologies Used

* Python
* Pandas
* Scikit-learn
* Streamlit
* Joblib
* Matplotlib

## Project Structure

```text
student-score-predictor/
│
├── app.py
├── student_data.csv
├── student_score_model.pkl
├── student_score_predictor.ipynb
├── requirements.txt
├── README.md
└── .gitignore
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd student-score-predictor
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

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
```

## Interface

The application provides a simple interface where users can enter student details and receive an instant prediction.

## Note

The current model is trained on a small sample dataset created for learning and demonstration purposes. Therefore, the prediction confidence should not be interpreted as real-world academic certainty.

## Author

Sreenandha

---

Built using Python and Machine Learning.
