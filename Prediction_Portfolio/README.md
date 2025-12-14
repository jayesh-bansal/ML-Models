# Prediction Models Portfolio

This is a unified web application showcasing three machine learning models:
1.  **Financial Institution Customer Classification**
2.  **Price of Flight Prediction**
3.  **Rating Prediction**

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Data Setup (Important!)
Since the original datasets were likely on Kaggle or external, you need to place the training data CSV files in the corresponding model directories for re-training to work.

- Place `train.csv` (for Flight Price) in `models/flight/data/`
- Place financial data csv in `models/finance/data/`
- Place rating data csv in `models/rating/data/`

### 3. Train Models
Run the training scripts to generate the `.pkl` model files:
```bash
python models/flight/train.py
python models/finance/train.py
python models/rating/train.py
```

### 4. Run the Application
```bash
python app.py
```
Visit `http://127.0.0.1:5000` in your browser.
