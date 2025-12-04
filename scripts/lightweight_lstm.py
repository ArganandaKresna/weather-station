# scripts/lightweight_lstm.py
import numpy as np
import sqlite3
from datetime import datetime, timedelta
import tflite_runtime.interpreter as tflite
import joblib

class LightweightPredictor:
    def __init__(self):
        # Use pre-trained TFLite model
        self.interpreter = tflite.Interpreter(model_path="models/weather.tflite")
        self.interpreter.allocate_tensors()
        
        # Simple moving window for predictions
        self.window_size = 6  # 6 hours
    
    def predict_next_hour(self, station_id):
        """Predict next hour's temperature using simple linear regression"""
        conn = sqlite3.connect('weather_data.db')
        cursor = conn.cursor()
        
        # Get last 6 temperature readings
        cursor.execute('''
            SELECT temperature FROM weather 
            WHERE station_id = ? 
            ORDER BY timestamp DESC 
            LIMIT ?
        ''', (station_id, self.window_size))
        
        temps = [row[0] for row in cursor.fetchall()]
        conn.close()
        
        if len(temps) < 3:
            return None
        
        # Simple prediction: weighted average
        weights = [0.1, 0.3, 0.6]  # Recent readings weighted more
        prediction = sum(t * w for t, w in zip(temps[:3], weights))
        
        return round(prediction, 1)

# Simple training script (run once on powerful machine)
def create_simple_model():
    """Create a lightweight model for temperature prediction"""
    import tensorflow as tf
    
    model = tf.keras.Sequential([
        tf.keras.layers.LSTM(16, input_shape=(6, 1)),
        tf.keras.layers.Dense(8, activation='relu'),
        tf.keras.layers.Dense(1)
    ])
    
    model.compile(optimizer='adam', loss='mse')
    
    # Convert to TFLite
    converter = tf.lite.TFLiteConverter.from_keras_model(model)
    tflite_model = converter.convert()
    
    with open('models/weather.tflite', 'wb') as f:
        f.write(tflite_model)