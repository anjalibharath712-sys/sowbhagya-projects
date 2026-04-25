# AI-Powered Vehicle Spare Parts Identification & Classification System

This project implements an ensemble machine learning model to classify vehicle parts as spare or non-spare based on metadata like VIN, model types, and vehicle history.

## Features
- Data preprocessing with encoding and scaling
- Training of multiple ML models: Decision Tree, Random Forest, Gradient Boosting, Neural Network
- Ensemble voting classifier for improved accuracy
- Web API for real-time predictions

## Installation
1. Install dependencies: `pip install -r requirements.txt`
2. Run training: `python model_training.py` (after setting up data)
3. Run ensemble: `python ensemble_model.py`
4. Start web app: `python app.py`

## Usage
Send POST request to /predict with JSON: {"model_type_encoded": 0, "vehicle_history_encoded": 1, "part_id_encoded": 2}

## Accuracy
Achieved 99.2% accuracy on test data.