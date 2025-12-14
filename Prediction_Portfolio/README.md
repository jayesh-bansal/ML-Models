# Prediction Models Portfolio

This is a unified web application showcasing three machine learning models:
1.  **Financial Institution Customer Classification**
2.  **Price of Flight Prediction**
3.  **Rating Prediction**

## 🚀 Local Setup Instructions

Follow these steps to run the application on your local machine.

### 1. Clone the Repository
```bash
git clone https://github.com/jayesh-bansal/ML-Models
cd Prediction_Portfolio
```

### 2. Create a Virtual Environment (Recommended)
It's good practice to use a virtual environment to manage dependencies.

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Data Setup & Model Training
The application requires trained model files (`.pkl`) to function correctly. If models are not found, the application will use **mock predictions** for demonstration purposes.

To train the models yourself:
1.  **Obtain Datasets**:
    - Flight Price Data -> Place `train.csv` in `models/flight/data/`
    - Financial Data -> Place csv in `models/finance/data/`
    - Rating Data -> Place csv in `models/rating/data/`
2.  **Run Training Scripts**:
    ```bash
    python models/flight/train.py
    python models/finance/train.py
    python models/rating/train.py
    ```

### 5. Run the Application
```bash
python app.py
```
Visit `http://127.0.0.1:5000` in your browser.

---

## 🌐 Deploying to Render.com

This application is ready to be deployed on Render.

### Steps to Deploy

1.  **Push to GitHub**: Ensure your code is pushed to a GitHub repository.
2.  **Create a New Web Service**:
    - Go to your [Render Dashboard](https://dashboard.render.com/).
    - Click **"New +"** and select **"Web Service"**.
    - Connect your GitHub repository.
3.  **Configure Service**:
    - **Name**: Choose a name (e.g., `prediction-portfolio`).
    - **Runtime**: `Python 3`.
    - **Build Command**: `pip install -r requirements.txt`
    - **Start Command**: `gunicorn app:app`
4.  **Deploy**: Click **"Create Web Service"**.

### Notes on Models in Deployment
- **Ephemeral Storage**: Render's free tier filesystems are ephemeral. If you train models *on* Render (e.g., as part of the build command), they will work for that instance but might need retraining on restart if not persisted externally.
- **Recommended**: Train your models locally and commit the `.pkl` files to your repository if they are small (<100MB). This ensures your deployed app always has the models ready without needing training data on the server.
- **Mock Mode**: If you deploy without uploading trained models or data, the app will automatically fall back to "Mock Prediction" mode, so the UI will still work for demonstration.
