from flask import Flask, render_template, request, jsonify
import pandas as pd
import numpy as np
import joblib
import os
import random

app = Flask(__name__)

# --- Model Loading Logic ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODELS_DIR = os.path.join(BASE_DIR, 'models')

def load_model(path_suffix):
    path = os.path.join(MODELS_DIR, path_suffix)
    if os.path.exists(path):
        try:
            return joblib.load(path)
        except Exception as e:
            print(f"Error loading model at {path}: {e}")
            return None
    return None

models = {
    'flight': load_model('flight/model.pkl'),
    'finance': load_model('finance/model.pkl'),
    'rating': load_model('rating/model.pkl')
}

# --- Routes ---

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/flight', methods=['GET', 'POST'])
def flight():
    prediction = None
    if request.method == 'POST':
        try:
            # Collect data
            data = {
                'airline': [request.form['airline']],
                'source_city': [request.form['source_city']],
                'departure_time': [request.form['departure_time']],
                'stops': [request.form['stops']],
                'arrival_time': [request.form['arrival_time']],
                'destination_city': [request.form['destination_city']],
                'class': [request.form['class']],
                'duration': [float(request.form['duration'])],
                'days_left': [int(request.form['days_left'])]
            }
            df = pd.DataFrame(data)

            if models['flight']:
                result = models['flight'].predict(df)[0]
                prediction = f"₹ {round(result, 2)}"
            else:
                # Mock Prediction
                mock_price = random.uniform(2000, 15000) # Random reasonable price
                if request.form['class'] == 'Business':
                    mock_price *= 3 # Higher for business
                prediction = f"₹ {round(mock_price, 2)} (Mock Prediction)"
        except Exception as e:
            prediction = f"Error: {str(e)}"
            
    return render_template('flight.html', prediction=prediction)

@app.route('/finance', methods=['GET', 'POST'])
def finance():
    prediction = None
    if request.method == 'POST':
        try:
            data = {
                'CreditScore': [int(request.form['CreditScore'])],
                'Geography': [request.form['Geography']],
                'Gender': [request.form['Gender']],
                'Age': [int(request.form['Age'])],
                'Tenure': [int(request.form['Tenure'])],
                'Balance': [float(request.form['Balance'])],
                'NumOfProducts': [int(request.form['NumOfProducts'])],
                'HasCrCard': [int(request.form.get('HasCrCard', 0))],
                'IsActiveMember': [int(request.form.get('IsActiveMember', 0))],
                'EstimatedSalary': [float(request.form['EstimatedSalary'])]
            }
            df = pd.DataFrame(data)

            if models['finance']:
                result = models['finance'].predict(df)[0]
                prediction = "Likely to Churn" if result == 1 else "Likely to Stay"
            else:
                 # Mock Prediction
                mock_res = random.choice(["Likely to Churn", "Likely to Stay"])
                prediction = f"{mock_res} (Mock Prediction)"
        except Exception as e:
            prediction = f"Error: {str(e)}"

    return render_template('finance.html', prediction=prediction)

@app.route('/rating', methods=['GET', 'POST'])
def rating():
    prediction = None
    if request.method == 'POST':
        try:
             data = {
                'review': [request.form['review']],
                'latitude': [float(request.form['latitude'])],
                'longitude': [float(request.form['longitude'])]
            }
             df = pd.DataFrame(data)
             
             if models['rating']:
                result = models['rating'].predict(df)[0]
                # Clip to 1-5 range essentially
                result = max(1, min(5, result))
                prediction = f"{round(result, 1)}"
             else:
                # Mock Prediction
                mock_rating = random.uniform(1.0, 5.0)
                prediction = f"{round(mock_rating, 1)} (Mock Prediction)"
        except Exception as e:
            prediction = f"Error: {str(e)}"

    return render_template('rating.html', prediction=prediction)

if __name__ == '__main__':
    app.run(debug=True)
