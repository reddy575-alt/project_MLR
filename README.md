# Bike Rental Demand Prediction using Multiple Linear Regression

A machine learning web application that forecasts daily bike rental demand using calendar, weather, and rider-related input features. The trained Multiple Linear Regression model is served through a Flask application.

## Overview

This project is based on the Capital Bikeshare daily rental dataset. Users enter calendar details, weather conditions, and rider counts in a web form. The Flask application passes the submitted values to the saved regression model and displays the predicted daily rental count.

## Tech Stack

- **Python** – application logic
- **Pandas / NumPy** – data and numerical operations
- **Scikit-learn** – Multiple Linear Regression model
- **Flask** – web application and form handling
- **HTML / CSS / JavaScript** – user interface and client-side validation
- **Pickle** – loading the trained model
- **Render** – deployment

## Input Features

The application accepts 14 input values covering:

- **Calendar:** instant, season, year, month, weekday, holiday, and working day
- **Weather:** weather situation, normalized temperature, feels-like temperature, humidity, and windspeed
- **Rider counts:** casual and registered riders

The model returns a predicted daily rental count (`cnt`).

## Application Flow

1. Open the web application.
2. Enter the calendar, weather, and rider information.
3. Submit the form.
4. Flask reads the submitted values and passes them to the saved model.
5. The predicted daily rental count is displayed on the page.

## Run Locally

```bash
git clone https://github.com/reddy575-alt/project_MLR.git
cd project_MLR
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\\Scripts\\activate
```

Install dependencies and start the application:

```bash
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## Live Demo

[Open the Bike Rental Forecast application](https://project-mlr.onrender.com/)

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
- The Flask application provides a home page and a `/predict` route.
- This project is intended for learning and demonstration. Prediction quality depends on the training data, selected input features, and model validation.

## Author

**Macha G R P Himavantha Reddy**  
Computer Science | Python | Machine Learning
