# scripts/mqtt_subscriber.py
import paho.mqtt.client as mqtt
import json
import logging
from db_setup import WeatherDB

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(message)s',
    handlers=[
        logging.FileHandler('/var/log/weather_mqtt.log'),
        logging.StreamHandler()
    ]
)

class WeatherSubscriber:
    def __init__(self):
        self.db = WeatherDB()
        self.client = mqtt.Client()
        
    def on_connect(self, client, userdata, flags, rc):
        if rc == 0:
            logging.info("Connected to MQTT broker")
            client.subscribe("weather/+/data")
        else:
            logging.error(f"Connection failed: {rc}")
    
    def on_message(self, client, userdata, msg):
        try:
            data = json.loads(msg.payload.decode())
            logging.info(f"Received: {data}")
            
            # Insert to database
            self.db.insert_data(data)
            
            # Optional: Trigger prediction
            if data.get('temperature') is not None:
                self.predict_trend(data)
                
        except Exception as e:
            logging.error(f"Error processing message: {e}")
    
    def predict_trend(self, data):
        """Simple moving average prediction (lightweight)"""
        # Get last 6 readings
        recent = self.db.get_recent_data(data.get('station_id'), hours=6)
        if len(recent) >= 3:
            temps = [r[3] for r in recent[-3:]]  # temperature column
            avg_temp = sum(temps) / len(temps)
            logging.info(f"3-hour avg temp: {avg_temp:.2f}°C")
    
    def run(self):
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message
        
        # Use localhost for security
        self.client.connect("localhost", 1883, 60)
        self.client.loop_forever()

if __name__ == "__main__":
    subscriber = WeatherSubscriber()
    subscriber.run()