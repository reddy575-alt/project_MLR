# House Price Prediction using Multiple Linear Regression

A machine learning web application that predicts house prices from user-provided input features using a trained Multiple Linear Regression model.

## Overview

This project demonstrates a practical ML deployment workflow: loading a saved model, accepting form data through a Flask application, generating a prediction, and displaying the result through an HTML interface.

## Tech Stack

- **Python** – application logic
- **Pandas / NumPy** – data and numerical operations
- **Scikit-learn** – machine learning model
- **Flask** – web application and request handling
- **HTML / CSS** – user interface
- **Pickle** – loading the trained model
- **Render** – deployment

## Application Flow

1. Open the web application.
2. Enter the required house features in the form.
3. Flask receives the submitted values.
4. The values are converted to numeric inputs and passed to the trained model.
5. The predicted house price is displayed on the page.

## Run Locally

```bash
git clone https://github.com/reddy575-alt/project_MLR.git
cd project_MLR
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

Install dependencies and start the application:

```bash
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## Live Demo

[Open the deployed application](https://project-mlr.onrender.com/)

## Repository Structure

```text
project_MLR/
├── app.py
├── model_mlr.pkl
├── requirements.txt
├── templates/
│   └── index.html
└── README.md
```

## Notes

- The trained model is loaded from `model_mlr.pkl`.
- The Flask application exposes a home page and a prediction route.
- This project is intended for learning and demonstration. Prediction quality depends on the training data and model validation.

## Author

**Macha G R P Himavantha Reddy**  
Computer Science | Python | Machine Learning
