# scripts/db_setup.py
import sqlite3
import json
from datetime import datetime

class WeatherDB:
    def __init__(self, db_path='weather_data.db'):
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self.create_tables()
    
    def create_tables(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS weather (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                station_id TEXT,
                temperature REAL,
                humidity REAL,
                pressure REAL,
                wind_speed REAL,
                rainfall REAL,
                battery REAL
            )
        ''')
        
        # Index for faster queries
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_timestamp ON weather(timestamp)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_station ON weather(station_id)')
        
        self.conn.commit()
    
    def insert_data(self, data):
        cursor = self.conn.cursor()
        cursor.execute('''
            INSERT INTO weather 
            (station_id, temperature, humidity, pressure, wind_speed, rainfall, battery)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            data.get('station_id'),
            data.get('temperature'),
            data.get('humidity'),
            data.get('pressure'),
            data.get('wind_speed'),
            data.get('rainfall'),
            data.get('battery')
        ))
        self.conn.commit()
    
    def get_recent_data(self, station_id=None, hours=24):
        cursor = self.conn.cursor()
        if station_id:
            cursor.execute('''
                SELECT * FROM weather 
                WHERE station_id = ? AND timestamp > datetime('now', ?)
                ORDER BY timestamp DESC
            ''', (station_id, f'-{hours} hours'))
        else:
            cursor.execute('''
                SELECT * FROM weather 
                WHERE timestamp > datetime('now', ?)
                ORDER BY timestamp DESC
            ''', (f'-{hours} hours',))
        return cursor.fetchall()