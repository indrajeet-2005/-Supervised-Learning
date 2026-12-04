
import streamlit as st
import pandas as pd
import pickle
from pathlib import Path

# Get the directory where app.py is located
BASE_DIR = Path(__file__).resolve().parent

# Load trained model
with open(BASE_DIR / "house_price_model.pkl", "rb") as file:
    model = pickle.load(file)

# Load model features
with open(BASE_DIR / "model_features.pkl", "rb") as file:
    features = pickle.load(file)
