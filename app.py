import numpy as np
import flask
from flask import Flask, render_template, request
import sklearn
from sklearn.linear_model import LinearRegression
import pickle
import pandas as pd
import warnings
warnings.filterwarnings("ignore")
with open("model_mlr.pkl", "rb") as f:
    r = pickle.load(f)

app = Flask(__name__)

@app.route("/")
def main_page():
    return render_template("index.html", prediction=None)

@app.route("/predict", methods=['GET','POST'])
def val():
    a = [float(i) for i in request.form.values()]
    b = r.predict([a])
    if b<0:
        return render_template("index.html",prediction=0)
    else:
        return render_template("index.html", prediction=b)
if __name__ == "__main__":
    app.run(debug=True)