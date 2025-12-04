# scripts/dashboard.py
from flask import Flask, render_template, jsonify
from db_setup import WeatherDB
from datetime import datetime, timedelta
import json

app = Flask(__name__)
db = WeatherDB()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/current')
def current_data():
    data = db.get_recent_data(hours=1)
    if data:
        latest = data[0]
        return jsonify({
            'station_id': latest[2],
            'temperature': latest[3],
            'humidity': latest[4],
            'pressure': latest[5],
            'timestamp': latest[1]
        })
    return jsonify({})

@app.route('/api/history/<hours>')
def history(hours):
    data = db.get_recent_data(hours=int(hours))
    result = []
    for row in data:
        result.append({
            'time': row[1],
            'temperature': row[3],
            'humidity': row[4]
        })
    return jsonify(result)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)