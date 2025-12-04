# Raspberry Pi 5 Weather Station Server with Predictive Analytics

## 📊 System Architecture Diagram
```
┌─────────────────────────────────────────────────────────────────────────┐
│                        EXTERNAL WEATHER STATION                          │
│    [Sensors] → [Microcontroller] → [WiFi/Radio] → MQTT Protocol          │
└──────────────────────────────────────┬──────────────────────────────────┘
                                       │
┌──────────────────────────────────────▼──────────────────────────────────┐
│                      RASPBERRY PI 5 SERVER                              │
│                                                                          │
│  ┌────────────┐    ┌────────────┐    ┌────────────┐    ┌────────────┐  │
│  │  MQTT      │    │  Data      │    │  LSTM      │    │  Web       │  │
│  │  Broker    │───▶│  Pipeline  │───▶│  Inference │───▶│  Dashboard │  │
│  │ (Mosquitto)│    │ (Python)   │    │  Engine    │    │  (Flask)   │  │
│  └────────────┘    └────────────┘    └────────────┘    └────────────┘  │
│         │                │                     │               │        │
│         ▼                ▼                     ▼               ▼        │
│  ┌────────────┐  ┌────────────┐      ┌────────────┐   ┌─────────────┐ │
│  │  Real-time │  │ Historical │      │ Predictions│   │  REST API   │ │
│  │  Cache     │  │ Database   │      │  Database  │   │  Port:5000  │ │
│  │ (Redis)    │  │ (SQLite)   │      │  (SQLite)  │   │             │ │
│  └────────────┘  └────────────┘      └────────────┘   └─────────────┘ │
└─────────────────────────────────────────────────────────────────────────┘
       │                    │                     │               │
       └────────────────────┴─────────────────────┴───────────────┘
                                      │
┌─────────────────────────────────────▼───────────────────────────────────┐
│                             END USERS                                   │
│                    Web Browser / Mobile App / API Clients               │
└─────────────────────────────────────────────────────────────────────────┘
```
## 🎯 Project Goals
---
1. Real-time Data Collection: Receive weather data via MQTT from remote stations
2. Efficient Storage: Store historical data with minimal resource usage
3. Predictive Analytics: Implement LSTM for weather forecasting
4. Visualization Dashboard: Provide real-time monitoring interface
5. High Reliability: 24/7 operation with fault tolerance
6. Resource Efficiency: Optimized for Raspberry Pi 5 constraints

## ⚙️ Technical Specifications
---
### Hardware Requirements

- Raspberry Pi 5 (4GB or 8GB recommended)
- MicroSD card (32GB+ Class 10) or SSD (recommended)
- Stable power supply (USB-C 5V/3A minimum)
- Network connection (Ethernet preferred)
- Optional: Heat sink/fan for 24/7 operation

### Software Stack
```
Operating System: Raspberry Pi OS Lite (64-bit)
MQTT Broker: Mosquitto
Database: SQLite (primary), Redis (cache)
Backend: Python 3.9+
ML Framework: TensorFlow Lite
Web Framework: Flask
Monitoring: Custom health checks
```
## Project Structure
```
weather-station-server/
├── README.md                          # This documentation
├── LICENSE                            # MIT License
├── requirements.txt                   # Python dependencies
├── setup.sh                          # Installation script
├── config/
│   ├── mosquitto/
│   │   └── weather.conf              # MQTT broker configuration
│   ├── nginx/
│   │   └── weather-dashboard         # Nginx configuration
│   └── systemd/                      # Service files
│       ├── weather-mqtt.service
│       ├── weather-processor.service
│       └── weather-dashboard.service
├── scripts/
│   ├── setup/                        # Setup scripts
│   │   ├── 01-system-optimization.sh
│   │   ├── 02-mqtt-setup.sh
│   │   ├── 03-python-setup.sh
│   │   └── 04-services-setup.sh
│   ├── database/
│   │   ├── db_setup.py               # Database initialization
│   │   ├── db_backup.py              # Backup utility
│   │   └── db_cleanup.py             # Data retention management
│   ├── mqtt/
│   │   ├── subscriber.py             # MQTT message processor
│   │   ├── publisher.py              # Test publisher
│   │   └── topics.json               # MQTT topic definitions
│   ├── models/
│   │   ├── train_lstm.py             # Model training (offline)
│   │   ├── predict.py                # Real-time predictions
│   │   └── model_utils.py            # Model utilities
│   ├── api/
│   │   ├── app.py                    # Flask application
│   │   ├── routes.py                 API endpoints
│   │   ├── middleware.py             # Request/response handlers
│   │   └── static/                   # Static assets
│   └── monitoring/
│       ├── health_check.py           # System health monitoring
│       ├── alerts.py                 # Alert system
│       └── metrics.py                # Performance metrics
├── data/
│   ├── database/
│   │   └── weather.db                # SQLite database
│   ├── models/
│   │   ├── lstm_model.tflite         # Trained LSTM model
│   │   └── scaler.pkl                # Data scaler
│   ├── backups/                      # Automatic backups
│   └── logs/                         # Application logs
├── tests/
│   ├── unit/                         # Unit tests
│   ├── integration/                  # Integration tests
│   └── performance/                  # Performance tests
├── docs/
│   ├── API.md                        # API documentation
│   ├── DEPLOYMENT.md                 # Deployment guide
│   ├── MAINTENANCE.md                # Maintenance procedures
│   └── TROUBLESHOOTING.md           # Troubleshooting guide
└── docker/
    ├── docker-compose.yml            # Alternative Docker setup
    └── Dockerfile                    # Container definition
```

## 🔧 Installation & Setup

### Phase 1: System Preparation

1.1 Create Project Directory

```bash
# Create main project directory
sudo mkdir -p /opt/weather-station
sudo chown -R $USER:$USER /opt/weather-station
cd /opt/weather-station

# Clone or create project structure
mkdir -p {config,scripts,data,logs,backups,docs}
```

1.2 System Optimization Script

Create `scripts/setup/01-system-optimization.sh`:
```bash
#!/bin/bash
# System Optimization for Raspberry Pi 5 Weather Station
# Run with: sudo bash 01-system-optimization.sh

set -e

echo "========================================="
echo "Raspberry Pi 5 Weather Station Optimization"
echo "========================================="

# Update system
echo "[1/10] Updating system packages..."
apt update && apt upgrade -y

# Install essential tools
echo "[2/10] Installing essential tools..."
apt install -y \
    git curl wget vim htop \
    tmux screen \
    net-tools dnsutils \
    python3 python3-pip python3-venv \
    sqlite3 \
    mosquitto mosquitto-clients \
    nginx-light \
    fail2ban \
    logrotate \
    cron

# Set timezone
echo "[3/10] Setting timezone..."
timedatectl set-timezone Asia/Jakarta  # Change to your timezone
timedatectl set-ntp true

# Configure swap (safe amount)
echo "[4/10] Configuring swap..."
SWAP_SIZE="2048"  # 2GB for 8GB Pi 5
if [ $(free -g | awk '/^Mem:/ {print $2}') -lt 4 ]; then
    SWAP_SIZE="1024"  # 1GB for 4GB Pi 5
fi

cat > /etc/dphys-swapfile << EOF
# Weather Station swap configuration
CONF_SWAPSIZE=${SWAP_SIZE}
CONF_MAXSWAP=${SWAP_SIZE}
CONF_SWAPFACTOR=2
EOF

dphys-swapfile setup
dphys-swapfile swapon

# Optimize kernel parameters
echo "[5/10] Optimizing kernel parameters..."
cat >> /etc/sysctl.conf << EOF

# Weather Station Optimizations
# Network
net.core.rmem_max = 134217728
net.core.wmem_max = 134217728
net.ipv4.tcp_rmem = 4096 87380 134217728
net.ipv4.tcp_wmem = 4096 65536 134217728
net.core.netdev_max_backlog = 30000

# Memory
vm.swappiness = 10
vm.vfs_cache_pressure = 50
vm.dirty_ratio = 10
vm.dirty_background_ratio = 5

# File handles
fs.file-max = 2097152
EOF

sysctl -p

# Disable unnecessary services
echo "[6/10] Disabling unnecessary services..."
systemctl disable bluetooth
systemctl disable hciuart
systemctl disable avahi-daemon
systemctl disable triggerhappy
systemctl disable wolfram-engine
systemctl disable apt-daily-upgrade.timer

# Create application user
echo "[7/10] Creating application user..."
if ! id -u weather >/dev/null 2>&1; then
    useradd -r -m -s /bin/bash weather
    usermod -a -G weather $USER
fi

# Create directories with proper permissions
echo "[8/10] Setting up directories..."
mkdir -p /opt/weather-station/{data,logs,backups}
chown -R weather:weather /opt/weather-station
chmod 755 /opt/weather-station

# Setup log rotation
echo "[9/10] Configuring log rotation..."
cat > /etc/logrotate.d/weather-station << EOF
/opt/weather-station/logs/*.log {
    daily
    rotate 30
    compress
    delaycompress
    missingok
    notifempty
    create 640 weather weather
    postrotate
        systemctl reload weather-processor > /dev/null 2>&1 || true
    endscript
}
EOF

# Setup cron jobs
echo "[10/10] Setting up maintenance cron jobs..."
(crontab -l 2>/dev/null; cat << EOF
# Weather Station Maintenance
0 2 * * * /opt/weather-station/scripts/database/db_backup.py >> /opt/weather-station/logs/backup.log 2>&1
0 3 * * 0 /opt/weather-station/scripts/database/db_cleanup.py >> /opt/weather-station/logs/cleanup.log 2>&1
*/5 * * * * /opt/weather-station/scripts/monitoring/health_check.py >> /opt/weather-station/logs/health.log 2>&1
EOF
) | crontab -u weather -

echo "========================================="
echo "System optimization complete!"
echo "Please reboot for changes to take effect."
echo "========================================="
```

### Phase 2: MQTT Broker Setup

2.1 MQTT Configuration Script
Create `scripts/setup/02-mqtt-setup.sh`:
```bash
#!/bin/bash
# MQTT Broker Setup for Weather Station
# Run with: sudo bash 02-mqtt-setup.sh

set -e

echo "========================================="
echo "MQTT Broker Setup"
echo "========================================="

# Create MQTT configuration directory
mkdir -p /opt/weather-station/config/mosquitto

# Generate secure password
MQTT_PASSWORD=$(openssl rand -base64 32 | tr -d '/+=' | cut -c1-24)

# Create password file
touch /opt/weather-station/config/mosquitto/passwd
chmod 600 /opt/weather-station/config/mosquitto/passwd

# Create MQTT user
mosquitto_passwd -b /opt/weather-station/config/mosquitto/passwd weather_station ${MQTT_PASSWORD}

# Create Mosquitto configuration
cat > /opt/weather-station/config/mosquitto/weather.conf << EOF
# Weather Station MQTT Configuration
listener 1883
protocol mqtt
allow_anonymous false
password_file /opt/weather-station/config/mosquitto/passwd

listener 9001
protocol websockets

# Security
connection_messages true
log_dest file /opt/weather-station/logs/mosquitto.log
log_type error
log_type warning
log_type notice
log_type information
log_timestamp true

# Performance
max_connections -1
max_queued_messages 1000
max_inflight_messages 100
max_queued_bytes 0  # Unlimited
persistent_client_expiration 1d

# Message settings
message_size_limit 0  # Unlimited
retain_available true
store_clean_interval 3600

# QoS
max_qos 2

# Topics
include_dir /opt/weather-station/config/mosquitto/conf.d
EOF

# Link configuration to Mosquitto
ln -sf /opt/weather-station/config/mosquitto/weather.conf /etc/mosquitto/conf.d/weather.conf

# Restart Mosquitto
systemctl restart mosquitto
systemctl enable mosquitto

# Save credentials securely
cat > /opt/weather-station/config/mqtt_credentials.env << EOF
# MQTT Credentials - KEEP SECURE!
MQTT_USERNAME=weather_station
MQTT_PASSWORD=${MQTT_PASSWORD}
MQTT_HOST=localhost
MQTT_PORT=1883
EOF

chmod 600 /opt/weather-station/config/mqtt_credentials.env
chown weather:weather /opt/weather-station/config/mqtt_credentials.env

echo "========================================="
echo "MQTT Broker configured successfully!"
echo "Credentials saved to: /opt/weather-station/config/mqtt_credentials.env"
echo "========================================="
```

2.2 MQTT Topic Structure

Create `scripts/mqtt/topics.json`:
```json
{
  "topics": {
    "weather_data": "weather/station/{station_id}/data",
    "weather_status": "weather/station/{station_id}/status",
    "weather_config": "weather/station/{station_id}/config",
    "weather_alerts": "weather/alerts/{alert_type}",
    "system_health": "weather/system/health",
    "predictions": "weather/predictions/{station_id}"
  },
  "qos_levels": {
    "sensor_data": 1,
    "commands": 2,
    "alerts": 2,
    "status": 0
  },
  "retain_policies": {
    "last_will": true,
    "status": true,
    "config": true
  }
}
```

### Phase 3: Database Setup
3.1 Database Schema
Create `scripts/database/db_setup.py`:

```python
#!/usr/bin/env python3
"""
Database Setup for Weather Station
Creates SQLite database with optimized schema for time-series data
"""

import sqlite3
import logging
from datetime import datetime
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class WeatherDatabase:
    def __init__(self, db_path='/opt/weather-station/data/database/weather.db'):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = None
        self.setup_database()
    
    def setup_database(self):
        """Initialize database with all tables"""
        try:
            self.conn = sqlite3.connect(self.db_path)
            self.conn.execute('PRAGMA journal_mode = WAL;')  # Better concurrency
            self.conn.execute('PRAGMA synchronous = NORMAL;')  # Good balance
            self.conn.execute('PRAGMA cache_size = -2000;')  # 2MB cache
            self.conn.execute('PRAGMA foreign_keys = ON;')
            
            self.create_tables()
            self.create_indexes()
            self.create_views()
            
            logger.info(f"Database initialized: {self.db_path}")
            
        except Exception as e:
            logger.error(f"Database setup failed: {e}")
            raise
    
    def create_tables(self):
        """Create all necessary tables"""
        cursor = self.conn.cursor()
        
        # Main weather measurements table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS weather_measurements (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
                station_id VARCHAR(32) NOT NULL,
                
                -- Primary measurements
                temperature REAL,        -- °C
                humidity REAL,           -- %
                pressure REAL,           -- hPa
                
                -- Wind measurements
                wind_speed REAL,         -- m/s
                wind_direction REAL,     -- degrees
                wind_gust REAL,          -- m/s
                
                -- Precipitation
                rainfall REAL,           -- mm
                rainfall_rate REAL,      -- mm/h
                
                -- Solar radiation
                solar_radiation REAL,    -- W/m²
                uv_index REAL,
                
                -- Additional sensors
                soil_temperature REAL,   -- °C
                soil_moisture REAL,      -- %
                leaf_wetness REAL,       -- %
                
                -- Station health
                battery_voltage REAL,    -- V
                rssi INTEGER,            -- Signal strength
                packet_id INTEGER,       -- Sequential packet ID
                
                -- Metadata
                received_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                processed BOOLEAN DEFAULT 0,
                
                -- Constraints
                CHECK (temperature BETWEEN -50 AND 60),
                CHECK (humidity BETWEEN 0 AND 100),
                CHECK (pressure BETWEEN 800 AND 1100),
                CHECK (wind_speed >= 0),
                CHECK (battery_voltage BETWEEN 0 AND 5)
            )
        ''')
        
        # Weather stations registry
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS weather_stations (
                station_id VARCHAR(32) PRIMARY KEY,
                name VARCHAR(64) NOT NULL,
                location VARCHAR(128),
                latitude REAL,
                longitude REAL,
                altitude REAL,
                description TEXT,
                installed_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                last_seen DATETIME,
                is_active BOOLEAN DEFAULT 1,
                config JSON
            )
        ''')
        
        # Predictions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS weather_predictions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                station_id VARCHAR(32) NOT NULL,
                prediction_time DATETIME NOT NULL,
                forecast_horizon INTEGER NOT NULL,  -- hours ahead
                
                -- Predicted values
                predicted_temperature REAL,
                predicted_humidity REAL,
                predicted_pressure REAL,
                predicted_wind_speed REAL,
                predicted_rainfall REAL,
                
                -- Confidence intervals
                temp_confidence_low REAL,
                temp_confidence_high REAL,
                humidity_confidence_low REAL,
                humidity_confidence_high REAL,
                
                -- Model metadata
                model_version VARCHAR(32),
                prediction_accuracy REAL,
                features_used JSON,
                
                FOREIGN KEY (station_id) 
                    REFERENCES weather_stations(station_id) 
                    ON DELETE CASCADE
            )
        ''')
        
        # Alerts and notifications
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS weather_alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                station_id VARCHAR(32),
                alert_type VARCHAR(32) NOT NULL,
                alert_level VARCHAR(16) NOT NULL,  -- INFO, WARNING, CRITICAL
                message TEXT NOT NULL,
                threshold REAL,
                measured_value REAL,
                triggered_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                acknowledged BOOLEAN DEFAULT 0,
                acknowledged_at DATETIME,
                acknowledged_by VARCHAR(32)
            )
        ''')
        
        # System metrics for monitoring
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS system_metrics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                cpu_percent REAL,
                memory_percent REAL,
                disk_percent REAL,
                temperature REAL,
                mqtt_messages_per_minute INTEGER,
                db_inserts_per_minute INTEGER,
                uptime_seconds INTEGER
            )
        ''')
        
        # Data quality checks
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS data_quality (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                station_id VARCHAR(32),
                check_type VARCHAR(32),
                passed BOOLEAN,
                details TEXT,
                invalid_values JSON
            )
        ''')
        
        self.conn.commit()
        logger.info("Tables created successfully")
    
    def create_indexes(self):
        """Create optimized indexes for query performance"""
        cursor = self.conn.cursor()
        
        indexes = [
            # Weather measurements indexes
            "CREATE INDEX IF NOT EXISTS idx_measurements_timestamp ON weather_measurements(timestamp)",
            "CREATE INDEX IF NOT EXISTS idx_measurements_station ON weather_measurements(station_id)",
            "CREATE INDEX IF NOT EXISTS idx_measurements_station_time ON weather_measurements(station_id, timestamp DESC)",
            
            # Predictions indexes
            "CREATE INDEX IF NOT EXISTS idx_predictions_time ON weather_predictions(prediction_time)",
            "CREATE INDEX IF NOT EXISTS idx_predictions_station_horizon ON weather_predictions(station_id, forecast_horizon)",
            
            # Alerts indexes
            "CREATE INDEX IF NOT EXISTS idx_alerts_triggered ON weather_alerts(triggered_at DESC)",
            "CREATE INDEX IF NOT EXISTS idx_alerts_acknowledged ON weather_alerts(acknowledged, alert_level)",
            
            # System metrics indexes
            "CREATE INDEX IF NOT EXISTS idx_system_timestamp ON system_metrics(timestamp DESC)",
        ]
        
        for index_sql in indexes:
            cursor.execute(index_sql)
        
        self.conn.commit()
        logger.info("Indexes created successfully")
    
    def create_views(self):
        """Create useful views for common queries"""
        cursor = self.conn.cursor()
        
        # View for latest measurements per station
        cursor.execute('''
            CREATE VIEW IF NOT EXISTS latest_measurements AS
            SELECT 
                wm.*,
                ws.name as station_name,
                ws.location,
                ws.latitude,
                ws.longitude
            FROM weather_measurements wm
            JOIN weather_stations ws ON wm.station_id = ws.station_id
            WHERE wm.id IN (
                SELECT MAX(id) 
                FROM weather_measurements 
                GROUP BY station_id
            )
        ''')
        
        # View for hourly aggregates
        cursor.execute('''
            CREATE VIEW IF NOT EXISTS hourly_aggregates AS
            SELECT 
                station_id,
                strftime('%Y-%m-%d %H:00:00', timestamp) as hour,
                COUNT(*) as readings_count,
                AVG(temperature) as avg_temperature,
                MIN(temperature) as min_temperature,
                MAX(temperature) as max_temperature,
                AVG(humidity) as avg_humidity,
                AVG(pressure) as avg_pressure,
                SUM(rainfall) as total_rainfall,
                MAX(wind_speed) as max_wind_speed,
                AVG(solar_radiation) as avg_solar_radiation
            FROM weather_measurements
            GROUP BY station_id, hour
            ORDER BY hour DESC
        ''')
        
        # View for daily statistics
        cursor.execute('''
            CREATE VIEW IF NOT EXISTS daily_statistics AS
            SELECT 
                station_id,
                DATE(timestamp) as date,
                COUNT(*) as readings_count,
                AVG(temperature) as avg_temperature,
                MIN(temperature) as min_temperature,
                MAX(temperature) as max_temperature,
                SUM(rainfall) as total_rainfall,
                MAX(wind_speed) as max_wind_speed,
                MAX(wind_gust) as max_wind_gust
            FROM weather_measurements
            GROUP BY station_id, date
            ORDER BY date DESC
        ''')
        
        self.conn.commit()
        logger.info("Views created successfully")
    
    def initialize_sample_data(self):
        """Initialize with sample station data"""
        cursor = self.conn.cursor()
        
        sample_stations = [
            ('station_001', 'Main Weather Station', 'Garden', -6.2088, 106.8456, 8.0),
            ('station_002', 'Greenhouse Monitor', 'Greenhouse', -6.2090, 106.8458, 8.0),
            ('station_003', 'Roof Station', 'Building Roof', -6.2085, 106.8450, 15.0),
        ]
        
        cursor.executemany('''
            INSERT OR IGNORE INTO weather_stations 
            (station_id, name, location, latitude, longitude, altitude)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', sample_stations)
        
        self.conn.commit()
        logger.info("Sample data initialized")
    
    def close(self):
        """Close database connection"""
        if self.conn:
            self.conn.close()
            logger.info("Database connection closed")

if __name__ == "__main__":
    db = WeatherDatabase()
    db.initialize_sample_data()
    db.close()
    
    print("=" * 50)
    print("Database setup completed successfully!")
    print(f"Database location: /opt/weather-station/data/database/weather.db")
    print("=" * 50)
```

### Phase 4: Data Processing Pipeline
4.1 MQTT Subscriber & Data Processor
Create `scripts/mqtt/subscriber.py`:

```python
#!/usr/bin/env python3
"""
MQTT Subscriber for Weather Station Data
Receives, validates, processes, and stores weather data
"""

import json
import paho.mqtt.client as mqtt
import sqlite3
import logging
from datetime import datetime
from typing import Dict, Any, Optional
import hashlib
import time
from dataclasses import dataclass
from pathlib import Path
import sys

# Add project root to path
sys.path.append(str(Path(__file__).parent.parent.parent))

from scripts.monitoring.metrics import MetricsCollector

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('/opt/weather-station/logs/mqtt_processor.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


@dataclass
class WeatherData:
    """Data class for weather measurements"""
    station_id: str
    timestamp: datetime
    temperature: Optional[float] = None
    humidity: Optional[float] = None
    pressure: Optional[float] = None
    wind_speed: Optional[float] = None
    wind_direction: Optional[float] = None
    rainfall: Optional[float] = None
    solar_radiation: Optional[float] = None
    battery_voltage: Optional[float] = None
    rssi: Optional[int] = None
    packet_id: Optional[int] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for database insertion"""
        return {
            'station_id': self.station_id,
            'timestamp': self.timestamp.isoformat(),
            'temperature': self.temperature,
            'humidity': self.humidity,
            'pressure': self.pressure,
            'wind_speed': self.wind_speed,
            'wind_direction': self.wind_direction,
            'rainfall': self.rainfall,
            'solar_radiation': self.solar_radiation,
            'battery_voltage': self.battery_voltage,
            'rssi': self.rssi,
            'packet_id': self.packet_id
        }


class DataValidator:
    """Validates incoming weather data"""
    
    VALIDATION_RULES = {
        'temperature': {'min': -50, 'max': 60},
        'humidity': {'min': 0, 'max': 100},
        'pressure': {'min': 800, 'max': 1100},
        'wind_speed': {'min': 0, 'max': 150},
        'rainfall': {'min': 0, 'max': 500},
        'battery_voltage': {'min': 0, 'max': 5}
    }
    
    @classmethod
    def validate(cls, data: Dict[str, Any]) -> tuple[bool, list[str]]:
        """Validate weather data against rules"""
        errors = []
        
        # Check required fields
        if 'station_id' not in data:
            errors.append("Missing station_id")
        
        if 'timestamp' not in data:
            errors.append("Missing timestamp")
        
        # Validate numeric ranges
        for field, rules in cls.VALIDATION_RULES.items():
            if field in data and data[field] is not None:
                value = data[field]
                if not isinstance(value, (int, float)):
                    errors.append(f"{field} must be numeric")
                elif value < rules['min'] or value > rules['max']:
                    errors.append(f"{field} out of range: {value}")
        
        # Check for extreme changes (simple anomaly detection)
        if 'temperature' in data and data['temperature']:
            if abs(data['temperature']) > 50:  # Unlikely extreme
                errors.append(f"Suspicious temperature: {data['temperature']}")
        
        return len(errors) == 0, errors


class WeatherDataProcessor:
    """Main processor for weather data"""
    
    def __init__(self, db_path: str = '/opt/weather-station/data/database/weather.db'):
        self.db_path = db_path
        self.metrics = MetricsCollector()
        self.message_count = 0
        self.setup_database()
    
    def setup_database(self):
        """Initialize database connection"""
        self.conn = sqlite3.connect(self.db_path, check_same_thread=False)
        self.conn.execute('PRAGMA journal_mode = WAL;')
        logger.info("Database connection established")
    
    def process_message(self, topic: str, payload: str) -> bool:
        """Process incoming MQTT message"""
        start_time = time.time()
        
        try:
            # Parse JSON payload
            data = json.loads(payload)
            logger.debug(f"Received data: {data}")
            
            # Validate data
            is_valid, errors = DataValidator.validate(data)
            if not is_valid:
                logger.warning(f"Validation failed: {errors}")
                self.metrics.increment('validation_errors')
                return False
            
            # Create WeatherData object
            try:
                timestamp = datetime.fromisoformat(data['timestamp'].replace('Z', '+00:00'))
            except (KeyError, ValueError):
                timestamp = datetime.now()
            
            weather_data = WeatherData(
                station_id=data['station_id'],
                timestamp=timestamp,
                temperature=data.get('temperature'),
                humidity=data.get('humidity'),
                pressure=data.get('pressure'),
                wind_speed=data.get('wind_speed'),
                wind_direction=data.get('wind_direction'),
                rainfall=data.get('rainfall'),
                solar_radiation=data.get('solar_radiation'),
                battery_voltage=data.get('battery'),
                rssi=data.get('rssi'),
                packet_id=data.get('packet_id')
            )
            
            # Store in database
            success = self.store_data(weather_data)
            
            if success:
                # Update station last seen
                self.update_station_status(weather_data.station_id)
                
                # Check for alerts
                self.check_alerts(weather_data)
                
                # Trigger prediction if enough data
                if self.should_predict(weather_data.station_id):
                    self.trigger_prediction(weather_data.station_id)
                
                self.message_count += 1
                processing_time = time.time() - start_time
                self.metrics.record_processing_time(processing_time)
                
                logger.info(f"Processed message #{self.message_count} from {weather_data.station_id} "
                          f"in {processing_time:.3f}s")
                return True
            else:
                return False
            
        except json.JSONDecodeError as e:
            logger.error(f"JSON decode error: {e}")
            self.metrics.increment('json_errors')
            return False
        except Exception as e:
            logger.error(f"Processing error: {e}", exc_info=True)
            self.metrics.increment('processing_errors')
            return False
    
    def store_data(self, data: WeatherData) -> bool:
        """Store weather data in database"""
        try:
            cursor = self.conn.cursor()
            
            insert_sql = '''
                INSERT INTO weather_measurements (
                    station_id, timestamp, temperature, humidity, pressure,
                    wind_speed, wind_direction, rainfall, solar_radiation,
                    battery_voltage, rssi, packet_id, processed
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
            '''
            
            cursor.execute(insert_sql, (
                data.station_id,
                data.timestamp.isoformat(),
                data.temperature,
                data.humidity,
                data.pressure,
                data.wind_speed,
                data.wind_direction,
                data.rainfall,
                data.solar_radiation,
                data.battery_voltage,
                data.rssi,
                data.packet_id
            ))
            
            self.conn.commit()
            self.metrics.increment('db_inserts')
            return True
            
        except sqlite3.Error as e:
            logger.error(f"Database error: {e}")
            self.metrics.increment('db_errors')
            return False
    
    def update_station_status(self, station_id: str):
        """Update station last seen timestamp"""
        try:
            cursor = self.conn.cursor()
            cursor.execute(
                'UPDATE weather_stations SET last_seen = ? WHERE station_id = ?',
                (datetime.now().isoformat(), station_id)
            )
            self.conn.commit()
        except sqlite3.Error as e:
            logger.warning(f"Failed to update station status: {e}")
    
    def check_alerts(self, data: WeatherData):
        """Check for alert conditions"""
        alerts = []
        
        # Temperature alerts
        if data.temperature is not None:
            if data.temperature > 35:
                alerts.append(('HIGH_TEMPERATURE', 'WARNING', 
                             f"High temperature: {data.temperature}°C"))
            elif data.temperature < 10:
                alerts.append(('LOW_TEMPERATURE', 'WARNING',
                             f"Low temperature: {data.temperature}°C"))
        
        # Humidity alerts
        if data.humidity is not None and data.humidity > 90:
            alerts.append(('HIGH_HUMIDITY', 'INFO',
                         f"High humidity: {data.humidity}%"))
        
        # Battery alerts
        if data.battery_voltage is not None and data.battery_voltage < 3.3:
            alerts.append(('LOW_BATTERY', 'CRITICAL',
                         f"Low battery: {data.battery_voltage}V"))
        
        # Store alerts
        for alert_type, level, message in alerts:
            self.store_alert(data.station_id, alert_type, level, message,
                           getattr(data, alert_type.lower(), None))
    
    def store_alert(self, station_id: str, alert_type: str, level: str, 
                   message: str, value: Optional[float] = None):
        """Store alert in database"""
        try:
            cursor = self.conn.cursor()
            cursor.execute('''
                INSERT INTO weather_alerts 
                (station_id, alert_type, alert_level, message, measured_value)
                VALUES (?, ?, ?, ?, ?)
            ''', (station_id, alert_type, level, message, value))
            self.conn.commit()
            logger.warning(f"Alert generated: {level} - {message}")
        except sqlite3.Error as e:
            logger.error(f"Failed to store alert: {e}")
    
    def should_predict(self, station_id: str) -> bool:
        """Determine if prediction should be triggered"""
        # Simple logic: predict every hour
        cursor = self.conn.cursor()
        cursor.execute('''
            SELECT COUNT(*) FROM weather_measurements 
            WHERE station_id = ? AND timestamp > datetime('now', '-1 hour')
        ''', (station_id,))
        count = cursor.fetchone()[0]
        return count >= 12  # At least 12 readings in last hour
    
    def trigger_prediction(self, station_id: str):
        """Trigger prediction process"""
        # This would call the LSTM prediction model
        logger.info(f"Triggering prediction for station {station_id}")
        # In production, this would publish to a prediction queue
    
    def close(self):
        """Cleanup resources"""
        if hasattr(self, 'conn'):
            self.conn.close()
        logger.info("Processor shutdown complete")


class MQTTSubscriber:
    """MQTT Client for subscribing to weather data"""
    
    def __init__(self, processor: WeatherDataProcessor):
        self.processor = processor
        self.client = mqtt.Client(client_id="weather_processor")
        self.setup_callbacks()
        
        # Load MQTT credentials
        self.load_credentials()
    
    def load_credentials(self):
        """Load MQTT credentials from environment file"""
        try:
            creds_path = Path('/opt/weather-station/config/mqtt_credentials.env')
            if creds_path.exists():
                with open(creds_path) as f:
                    for line in f:
                        if '=' in line and not line.startswith('#'):
                            key, value = line.strip().split('=', 1)
                            if key == 'MQTT_USERNAME':
                                self.username = value
                            elif key == 'MQTT_PASSWORD':
                                self.password = value
        except Exception as e:
            logger.warning(f"Failed to load credentials: {e}")
            # Fallback to defaults
            self.username = "weather_station"
            self.password = "weather_station_pass"
    
    def setup_callbacks(self):
        """Setup MQTT client callbacks"""
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message
        self.client.on_disconnect = self.on_disconnect
    
    def on_connect(self, client, userdata, flags, rc):
        """Connection callback"""
        if rc == 0:
            logger.info("Connected to MQTT broker")
            # Subscribe to weather topics
            client.subscribe("weather/station/+/data", qos=1)
            client.subscribe("weather/station/+/status", qos=0)
            logger.info("Subscribed to weather topics")
        else:
            logger.error(f"Connection failed with code {rc}")
    
    def on_message(self, client, userdata, msg):
        """Message callback"""
        logger.debug(f"Received message on {msg.topic}")
        self.processor.process_message(msg.topic, msg.payload.decode())
    
    def on_disconnect(self, client, userdata, rc):
        """Disconnection callback"""
        if rc != 0:
            logger.warning(f"Unexpected disconnection (rc={rc}), reconnecting...")
            time.sleep(5)
            self.connect()
    
    def connect(self):
        """Connect to MQTT broker"""
        self.client.username_pw_set(self.username, self.password)
        self.client.connect("localhost", 1883, 60)
    
    def run(self):
        """Run the MQTT subscriber"""
        self.connect()
        logger.info("Starting MQTT subscriber...")
        
        try:
            self.client.loop_forever()
        except KeyboardInterrupt:
            logger.info("Shutdown requested...")
        finally:
            self.client.disconnect()
            self.processor.close()
            logger.info("MQTT subscriber stopped")


if __name__ == "__main__":
    logger.info("Starting Weather Data Processor")
    
    try:
        processor = WeatherDataProcessor()
        subscriber = MQTTSubscriber(processor)
        subscriber.run()
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)
```
### Phase 5: LSTM Prediction Model

5.1 Model Training Script

Create `scripts/models/train_lstm.py`:
```python
#!/usr/bin/env python3
"""
LSTM Model Training for Weather Prediction
Trains model on historical data, saves as TensorFlow Lite
"""

import numpy as np
import pandas as pd
import sqlite3
from datetime import datetime, timedelta
import joblib
import json
import logging
from pathlib import Path
import sys

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class WeatherModelTrainer:
    """Trains LSTM models for weather prediction"""
    
    def __init__(self, db_path: str = '/opt/weather-station/data/database/weather.db'):
        self.db_path = db_path
        self.models_dir = Path('/opt/weather-station/data/models')
        self.models_dir.mkdir(parents=True, exist_ok=True)
        
    def load_training_data(self, station_id: str = None, days: int = 90):
        """Load historical data for training"""
        conn = sqlite3.connect(self.db_path)
        
        query = '''
            SELECT 
                timestamp,
                temperature,
                humidity,
                pressure,
                wind_speed,
                rainfall
            FROM weather_measurements
            WHERE timestamp > datetime('now', ?)
        '''
        
        params = [f'-{days} days']
        if station_id:
            query += ' AND station_id = ?'
            params.append(station_id)
        
        query += ' ORDER BY timestamp'
        
        df = pd.read_sql_query(query, conn, params=params, parse_dates=['timestamp'])
        conn.close()
        
        if df.empty:
            logger.warning(f"No training data found for last {days} days")
            return None
        
        logger.info(f"Loaded {len(df)} records for training")
        return df
    
    def prepare_sequences(self, df: pd.DataFrame, sequence_length: int = 24,
                         target_col: str = 'temperature', horizon: int = 6):
        """Prepare sequences for LSTM training"""
        from sklearn.preprocessing import StandardScaler
        
        # Select features
        feature_cols = ['temperature', 'humidity', 'pressure', 'wind_speed']
        df = df[feature_cols].dropna()
        
        if len(df) < sequence_length + horizon:
            logger.warning("Insufficient data for sequence preparation")
            return None, None, None
        
        # Scale features
        scaler = StandardScaler()
        scaled_data = scaler.fit_transform(df)
        
        # Save scaler
        scaler_path = self.models_dir / f'scaler_{target_col}.pkl'
        joblib.dump(scaler, scaler_path)
        logger.info(f"Scaler saved to {scaler_path}")
        
        # Create sequences
        X, y = [], []
        for i in range(len(scaled_data) - sequence_length - horizon):
            X.append(scaled_data[i:i + sequence_length])
            
            # Target is the value `horizon` steps ahead
            if target_col == 'temperature':
                y.append(scaled_data[i + sequence_length + horizon, 0])
            elif target_col == 'humidity':
                y.append(scaled_data[i + sequence_length + horizon, 1])
            elif target_col == 'rainfall':
                # For rainfall, predict if it will rain (binary)
                rainfall_idx = feature_cols.index('rainfall') if 'rainfall' in feature_cols else -1
                if rainfall_idx >= 0:
                    y.append(1 if scaled_data[i + sequence_length + horizon, rainfall_idx] > 0 else 0)
        
        X = np.array(X)
        y = np.array(y)
        
        logger.info(f"Created {len(X)} sequences of length {sequence_length}")
        return X, y, scaler
    
    def train_temperature_model(self, station_id: str = None):
        """Train temperature prediction model"""
        try:
            # Import TensorFlow here to avoid unnecessary dependency
            import tensorflow as tf
            from tensorflow import keras
            from tensorflow.keras.models import Sequential
            from tensorflow.keras.layers import LSTM, Dense, Dropout, Input
            from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint
            
            # Load data
            df = self.load_training_data(station_id)
            if df is None or len(df) < 100:
                logger.warning("Insufficient data for training")
                return False
            
            # Prepare sequences
            X, y, scaler = self.prepare_sequences(df, target_col='temperature')
            if X is None:
                return False
            
            # Split data
            split_idx = int(len(X) * 0.8)
            X_train, X_test = X[:split_idx], X[split_idx:]
            y_train, y_test = y[:split_idx], y[split_idx:]
            
            # Build model (lightweight for Raspberry Pi)
            model = Sequential([
                Input(shape=(X.shape[1], X.shape[2])),
                LSTM(32, return_sequences=False),
                Dropout(0.2),
                Dense(16, activation='relu'),
                Dropout(0.2),
                Dense(8, activation='relu'),
                Dense(1)
            ])
            
            model.compile(
                optimizer=keras.optimizers.Adam(learning_rate=0.001),
                loss='mse',
                metrics=['mae', 'mse']
            )
            
            # Callbacks
            checkpoint_path = self.models_dir / 'temperature_model_best.keras'
            callbacks = [
                EarlyStopping(patience=10, restore_best_weights=True),
                ModelCheckpoint(checkpoint_path, save_best_only=True)
            ]
            
            # Train
            history = model.fit(
                X_train, y_train,
                validation_data=(X_test, y_test),
                epochs=50,
                batch_size=32,
                callbacks=callbacks,
                verbose=1
            )
            
            # Evaluate
            loss, mae, mse = model.evaluate(X_test, y_test, verbose=0)
            logger.info(f"Test MAE: {mae:.4f}, MSE: {mse:.4f}")
            
            # Save model
            model_path = self.models_dir / 'temperature_model.keras'
            model.save(model_path)
            
            # Convert to TensorFlow Lite
            converter = tf.lite.TFLiteConverter.from_keras_model(model)
            tflite_model = converter.convert()
            
            tflite_path = self.models_dir / 'temperature_model.tflite'
            with open(tflite_path, 'wb') as f:
                f.write(tflite_model)
            
            # Save model metadata
            metadata = {
                'station_id': station_id or 'all',
                'target': 'temperature',
                'features': ['temperature', 'humidity', 'pressure', 'wind_speed'],
                'sequence_length': 24,
                'horizon': 6,
                'training_date': datetime.now().isoformat(),
                'test_mae': float(mae),
                'test_mse': float(mse),
                'model_size': len(tflite_model)
            }
            
            metadata_path = self.models_dir / 'temperature_model_metadata.json'
            with open(metadata_path, 'w') as f:
                json.dump(metadata, f, indent=2)
            
            logger.info(f"Model saved to {tflite_path}")
            logger.info(f"Model metadata: {metadata}")
            
            return True
            
        except ImportError:
            logger.error("TensorFlow not installed. Install with: pip install tensorflow")
            return False
        except Exception as e:
            logger.error(f"Training failed: {e}", exc_info=True)
            return False
    
    def train_rainfall_model(self, station_id: str = None):
        """Train rainfall prediction model (classification)"""
        try:
            import tensorflow as tf
            from tensorflow import keras
            from sklearn.metrics import classification_report
            
            # Load data
            df = self.load_training_data(station_id, days=180)  # More data for rainfall
            if df is None:
                return False
            
            # Prepare sequences for rainfall prediction
            df['will_rain'] = (df['rainfall'] > 0).astype(int)
            feature_cols = ['temperature', 'humidity', 'pressure', 'wind_speed', 'will_rain']
            
            # Drop rows with NaN
            df = df[feature_cols].dropna()
            
            if len(df) < 100:
                return False
            
            # Scale numerical features
            from sklearn.preprocessing import StandardScaler
            scaler = StandardScaler()
            scaled_features = scaler.fit_transform(df[['temperature', 'humidity', 'pressure', 'wind_speed']])
            
            # Prepare sequences
            sequence_length = 12  # Shorter sequence for rainfall
            horizon = 3  # Predict 3 hours ahead
            
            X, y = [], []
            for i in range(len(df) - sequence_length - horizon):
                seq_features = scaled_features[i:i + sequence_length]
                seq_target = df['will_rain'].iloc[i + sequence_length + horizon]
                
                X.append(seq_features)
                y.append(seq_target)
            
            X = np.array(X)
            y = np.array(y)
            
            # Check class balance
            unique, counts = np.unique(y, return_counts=True)
            logger.info(f"Class distribution: {dict(zip(unique, counts))}")
            
            # Split data
            split_idx = int(len(X) * 0.8)
            X_train, X_test = X[:split_idx], X[split_idx:]
            y_train, y_test = y[:split_idx], y[split_idx:]
            
            # Build classification model
            from tensorflow.keras.models import Sequential
            from tensorflow.keras.layers import LSTM, Dense, Dropout, BatchNormalization
            
            model = Sequential([
                tf.keras.layers.Input(shape=(X.shape[1], X.shape[2])),
                LSTM(24, return_sequences=False),
                Dropout(0.3),
                Dense(12, activation='relu'),
                BatchNormalization(),
                Dense(6, activation='relu'),
                Dense(1, activation='sigmoid')
            ])
            
            model.compile(
                optimizer='adam',
                loss='binary_crossentropy',
                metrics=['accuracy', tf.keras.metrics.Precision(), tf.keras.metrics.Recall()]
            )
            
            # Train with class weights for imbalance
            from sklearn.utils.class_weight import compute_class_weight
            class_weights = compute_class_weight('balanced', classes=np.unique(y_train), y=y_train)
            class_weight_dict = dict(enumerate(class_weights))
            
            history = model.fit(
                X_train, y_train,
                validation_data=(X_test, y_test),
                epochs=30,
                batch_size=32,
                class_weight=class_weight_dict,
                verbose=1
            )
            
            # Evaluate
            y_pred = (model.predict(X_test) > 0.5).astype(int)
            logger.info("Classification Report:")
            logger.info(classification_report(y_test, y_pred))
            
            # Save model
            model_path = self.models_dir / 'rainfall_model.keras'
            model.save(model_path)
            
            # Convert to TFLite
            converter = tf.lite.TFLiteConverter.from_keras_model(model)
            tflite_model = converter.convert()
            
            tflite_path = self.models_dir / 'rainfall_model.tflite'
            with open(tflite_path, 'wb') as f:
                f.write(tflite_model)
            
            # Save rainfall scaler
            rainfall_scaler_path = self.models_dir / 'rainfall_scaler.pkl'
            joblib.dump(scaler, rainfall_scaler_path)
            
            logger.info(f"Rainfall model saved to {tflite_path}")
            return True
            
        except Exception as e:
            logger.error(f"Rainfall model training failed: {e}", exc_info=True)
            return False


def main():
    """Main training function"""
    logger.info("Starting model training pipeline")
    
    trainer = WeatherModelTrainer()
    
    # Train temperature model
    logger.info("Training temperature prediction model...")
    temp_success = trainer.train_temperature_model()
    
    # Train rainfall model
    logger.info("Training rainfall prediction model...")
    rain_success = trainer.train_rainfall_model()
    
    if temp_success or rain_success:
        logger.info("Model training completed successfully")
    else:
        logger.warning("Model training had issues")
    
    # Create summary
    summary = {
        'training_date': datetime.now().isoformat(),
        'temperature_model_trained': temp_success,
        'rainfall_model_trained': rain_success,
        'models_location': str(trainer.models_dir)
    }
    
    summary_path = trainer.models_dir / 'training_summary.json'
    with open(summary_path, 'w') as f:
        json.dump(summary, f, indent=2)
    
    logger.info(f"Training summary saved to {summary_path}")


if __name__ == "__main__":
    main()
```
### 5.2 Prediction Engine

Create `scripts/models/predict.py`:
```python
#!/usr/bin/env python3
"""
Real-time Weather Prediction Engine
Uses trained LSTM models to make predictions
"""

import numpy as np
import sqlite3
from datetime import datetime, timedelta
import joblib
import json
import logging
from pathlib import Path
import tflite_runtime.interpreter as tflite
from typing import Dict, Any, Optional
import sys

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class WeatherPredictor:
    """Makes predictions using trained LSTM models"""
    
    def __init__(self, db_path: str = '/opt/weather-station/data/database/weather.db'):
        self.db_path = db_path
        self.models_dir = Path('/opt/weather-station/data/models')
        
        # Load models
        self.temperature_model = self.load_model('temperature')
        self.rainfall_model = self.load_model('rainfall')
        
        # Load scalers
        self.temperature_scaler = self.load_scaler('temperature')
        self.rainfall_scaler = self.load_scaler('rainfall')
        
        # Load metadata
        self.metadata = self.load_metadata()
        
        logger.info("Weather Predictor initialized")
    
    def load_model(self, model_type: str):
        """Load TFLite model"""
        model_path = self.models_dir / f'{model_type}_model.tflite'
        if model_path.exists():
            interpreter = tflite.Interpreter(model_path=str(model_path))
            interpreter.allocate_tensors()
            logger.info(f"Loaded {model_type} model from {model_path}")
            return interpreter
        else:
            logger.warning(f"Model not found: {model_path}")
            return None
    
    def load_scaler(self, model_type: str):
        """Load data scaler"""
        scaler_path = self.models_dir / f'scaler_{model_type}.pkl'
        if scaler_path.exists():
            return joblib.load(scaler_path)
        return None
    
    def load_metadata(self):
        """Load model metadata"""
        metadata_path = self.models_dir / 'temperature_model_metadata.json'
        if metadata_path.exists():
            with open(metadata_path) as f:
                return json.load(f)
        return {}
    
    def get_recent_data(self, station_id: str, hours: int = 24) -> Optional[np.ndarray]:
        """Get recent data for prediction"""
        conn = sqlite3.connect(self.db_path)
        
        query = '''
            SELECT 
                temperature,
                humidity,
                pressure,
                wind_speed
            FROM weather_measurements
            WHERE station_id = ? 
                AND timestamp > datetime('now', ?)
            ORDER BY timestamp DESC
            LIMIT ?
        '''
        
        cursor = conn.cursor()
        cursor.execute(query, (station_id, f'-{hours} hours', hours))
        
        data = cursor.fetchall()
        conn.close()
        
        if len(data) < self.metadata.get('sequence_length', 24):
            logger.warning(f"Insufficient data for station {station_id}: {len(data)} records")
            return None
        
        # Convert to numpy array and reverse chronological order
        data_array = np.array(data[::-1])  # Oldest to newest
        
        # Scale data
        if self.temperature_scaler:
            data_scaled = self.temperature_scaler.transform(data_array)
            return data_scaled
        
        return data_array
    
    def predict_temperature(self, station_id: str, horizon: int = 6) -> Optional[Dict[str, Any]]:
        """Predict temperature for given horizon"""
        if not self.temperature_model:
            logger.error("Temperature model not loaded")
            return None
        
        # Get recent data
        recent_data = self.get_recent_data(station_id)
        if recent_data is None:
            return None
        
        # Prepare sequence (last N hours)
        seq_length = self.metadata.get('sequence_length', 24)
        sequence = recent_data[-seq_length:]
        sequence = sequence.reshape(1, seq_length, -1).astype(np.float32)
        
        # Run inference
        interpreter = self.temperature_model
        input_details = interpreter.get_input_details()
        output_details = interpreter.get_output_details()
        
        interpreter.set_tensor(input_details[0]['index'], sequence)
        interpreter.invoke()
        
        # Get prediction
        prediction_scaled = interpreter.get_tensor(output_details[0]['index'])[0][0]
        
        # Inverse transform
        dummy = np.zeros((1, self.temperature_scaler.n_features_in_))
        dummy[0, 0] = prediction_scaled  # Temperature is first feature
        prediction = self.temperature_scaler.inverse_transform(dummy)[0, 0]
        
        # Get confidence interval (simplified)
        confidence = 0.8  # Placeholder
        confidence_low = prediction - 2  # ±2°C
        confidence_high = prediction + 2
        
        result = {
            'station_id': station_id,
            'prediction_time': datetime.now().isoformat(),
            'forecast_horizon': horizon,
            'predicted_temperature': float(prediction),
            'temp_confidence_low': float(confidence_low),
            'temp_confidence_high': float(confidence_high),
            'model_version': self.metadata.get('training_date', 'unknown'),
            'features_used': self.metadata.get('features', [])
        }
        
        logger.info(f"Temperature prediction for {station_id}: {prediction:.1f}°C in {horizon}h")
        return result
    
    def predict_rainfall(self, station_id: str, horizon: int = 3) -> Optional[Dict[str, Any]]:
        """Predict rainfall probability"""
        if not self.rainfall_model:
            logger.warning("Rainfall model not loaded")
            return None
        
        # Get recent data (different sequence length for rainfall)
        conn = sqlite3.connect(self.db_path)
        
        query = '''
            SELECT 
                temperature,
                humidity,
                pressure,
                wind_speed,
                CASE WHEN rainfall > 0 THEN 1 ELSE 0 END as will_rain
            FROM weather_measurements
            WHERE station_id = ? 
                AND timestamp > datetime('now', ?)
            ORDER BY timestamp DESC
            LIMIT ?
        '''
        
        cursor = conn.cursor()
        cursor.execute(query, (station_id, '-12 hours', 12))
        data = cursor.fetchall()
        conn.close()
        
        if len(data) < 12:
            return None
        
        # Prepare data
        data_array = np.array(data[::-1])
        numerical_data = data_array[:, :4].astype(np.float32)
        
        # Scale numerical data
        if self.rainfall_scaler:
            scaled_numerical = self.rainfall_scaler.transform(numerical_data)
        else:
            scaled_numerical = numerical_data
        
        # Prepare sequence
        sequence = scaled_numerical[-12:]  # Last 12 hours
        sequence = sequence.reshape(1, 12, 4).astype(np.float32)
        
        # Run inference
        interpreter = self.rainfall_model
        input_details = interpreter.get_input_details()
        output_details = interpreter.get_output_details()
        
        interpreter.set_tensor(input_details[0]['index'], sequence)
        interpreter.invoke()
        
        # Get prediction probability
        probability = interpreter.get_tensor(output_details[0]['index'])[0][0]
        
        result = {
            'station_id': station_id,
            'prediction_time': datetime.now().isoformat(),
            'forecast_horizon': horizon,
            'rain_probability': float(probability),
            'will_rain': probability > 0.5,
            'confidence': abs(probability - 0.5) * 2  # Distance from 0.5
        }
        
        logger.info(f"Rainfall prediction for {station_id}: {probability:.1%} chance in {horizon}h")
        return result
    
    def store_prediction(self, prediction: Dict[str, Any]):
        """Store prediction in database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        if 'predicted_temperature' in prediction:
            insert_sql = '''
                INSERT INTO weather_predictions 
                (station_id, prediction_time, forecast_horizon,
                 predicted_temperature, temp_confidence_low, temp_confidence_high,
                 model_version, features_used)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            '''
            
            cursor.execute(insert_sql, (
                prediction['station_id'],
                prediction['prediction_time'],
                prediction['forecast_horizon'],
                prediction['predicted_temperature'],
                prediction.get('temp_confidence_low'),
                prediction.get('temp_confidence_high'),
                prediction.get('model_version', 'unknown'),
                json.dumps(prediction.get('features_used', []))
            ))
        
        elif 'rain_probability' in prediction:
            insert_sql = '''
                INSERT INTO weather_predictions 
                (station_id, prediction_time, forecast_horizon,
                 predicted_rainfall, model_version)
                VALUES (?, ?, ?, ?, ?)
            '''
            
            cursor.execute(insert_sql, (
                prediction['station_id'],
                prediction['prediction_time'],
                prediction['forecast_horizon'],
                prediction['rain_probability'],
                'rainfall_model_v1'
            ))
        
        conn.commit()
        conn.close()
        
        logger.debug(f"Prediction stored for {prediction['station_id']}")
    
    def run_predictions(self, station_ids: list = None):
        """Run predictions for all stations"""
        if station_ids is None:
            # Get all active stations
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT station_id FROM weather_stations WHERE is_active = 1")
            station_ids = [row[0] for row in cursor.fetchall()]
            conn.close()
        
        predictions = []
        
        for station_id in station_ids:
            try:
                # Predict temperature
                temp_pred = self.predict_temperature(station_id)
                if temp_pred:
                    self.store_prediction(temp_pred)
                    predictions.append(temp_pred)
                
                # Predict rainfall
                rain_pred = self.predict_rainfall(station_id)
                if rain_pred:
                    self.store_prediction(rain_pred)
                    predictions.append(rain_pred)
                
            except Exception as e:
                logger.error(f"Prediction failed for {station_id}: {e}")
        
        return predictions


def main():
    """Main prediction function"""
    logger.info("Starting weather predictions")
    
    predictor = WeatherPredictor()
    
    # Run predictions
    predictions = predictor.run_predictions()
    
    logger.info(f"Generated {len(predictions)} predictions")
    
    # Optional: Publish predictions via MQTT
    # publish_predictions(predictions)


if __name__ == "__main__":
    main()
```

### Phase 6: Web Dashboard & API

6.1 Flask API Application

Create `scripts/api/app.py`:
```python
#!/usr/bin/env python3
"""
Flask API for Weather Station Dashboard
Provides REST API endpoints for data access
"""

from flask import Flask, jsonify, request, render_template, send_file
from flask_cors import CORS
from datetime import datetime, timedelta
import sqlite3
import json
import logging
from pathlib import Path
import sys

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Configuration
DB_PATH = '/opt/weather-station/data/database/weather.db'
API_VERSION = '1.0'


class WeatherAPI:
    """API handler for weather data"""
    
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path
    
    def get_connection(self):
        """Get database connection"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row  # Return dictionaries
        return conn
    
    def get_stations(self):
        """Get list of all weather stations"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT 
                station_id, name, location, latitude, longitude, altitude,
                installed_at, last_seen, is_active
            FROM weather_stations
            ORDER BY name
        ''')
        
        stations = []
        for row in cursor.fetchall():
            stations.append(dict(row))
        
        conn.close()
        return stations
    
    def get_latest_data(self, station_id=None):
        """Get latest measurements"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        if station_id:
            cursor.execute('''
                SELECT * FROM latest_measurements 
                WHERE station_id = ?
            ''', (station_id,))
        else:
            cursor.execute('SELECT * FROM latest_measurements')
        
        data = []
        for row in cursor.fetchall():
            data.append(dict(row))
        
        conn.close()
        return data
    
    def get_historical_data(self, station_id, hours=24):
        """Get historical data for specified period"""
        conn = self.get_connection()
        
        query = '''
            SELECT 
                timestamp,
                temperature,
                humidity,
                pressure,
                wind_speed,
                rainfall,
                solar_radiation
            FROM weather_measurements
            WHERE station_id = ? 
                AND timestamp > datetime('now', ?)
            ORDER BY timestamp
        '''
        
        df = pd.read_sql_query(query, conn, 
                              params=(station_id, f'-{hours} hours'))
        conn.close()
        
        return df.to_dict('records')
    
    def get_predictions(self, station_id=None, limit=10):
        """Get weather predictions"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        if station_id:
            cursor.execute('''
                SELECT * FROM weather_predictions
                WHERE station_id = ?
                ORDER BY prediction_time DESC
                LIMIT ?
            ''', (station_id, limit))
        else:
            cursor.execute('''
                SELECT * FROM weather_predictions
                ORDER BY prediction_time DESC
                LIMIT ?
            ''', (limit,))
        
        predictions = []
        for row in cursor.fetchall():
            predictions.append(dict(row))
        
        conn.close()
        return predictions
    
    def get_system_health(self):
        """Get system health metrics"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Get latest system metrics
        cursor.execute('''
            SELECT * FROM system_metrics
            ORDER BY timestamp DESC
            LIMIT 1
        ''')
        
        metrics = cursor.fetchone()
        if metrics:
            metrics = dict(metrics)
        else:
            metrics = {}
        
        # Get recent alerts
        cursor.execute('''
            SELECT * FROM weather_alerts
            WHERE acknowledged = 0
            ORDER BY triggered_at DESC
            LIMIT 5
        ''')
        
        alerts = []
        for row in cursor.fetchall():
            alerts.append(dict(row))
        
        # Get data statistics
        cursor.execute('''
            SELECT 
                COUNT(*) as total_measurements,
                COUNT(DISTINCT station_id) as active_stations,
                MAX(timestamp) as latest_reading
            FROM weather_measurements
        ''')
        
        stats = dict(cursor.fetchone())
        
        conn.close()
        
        return {
            'metrics': metrics,
            'alerts': alerts,
            'statistics': stats,
            'timestamp': datetime.now().isoformat()
        }


# Initialize API handler
api = WeatherAPI()


# API Routes
@app.route('/')
def index():
    """Serve dashboard HTML"""
    return render_template('index.html')


@app.route('/api/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'version': API_VERSION
    })


@app.route('/api/stations', methods=['GET'])
def get_stations():
    """Get all weather stations"""
    stations = api.get_stations()
    return jsonify({
        'stations': stations,
        'count': len(stations)
    })


@app.route('/api/stations/<station_id>', methods=['GET'])
def get_station(station_id):
    """Get specific station details"""
    stations = api.get_stations()
    station = next((s for s in stations if s['station_id'] == station_id), None)
    
    if station:
        return jsonify(station)
    else:
        return jsonify({'error': 'Station not found'}), 404


@app.route('/api/data/latest', methods=['GET'])
def get_latest():
    """Get latest measurements"""
    station_id = request.args.get('station_id')
    data = api.get_latest_data(station_id)
    
    return jsonify({
        'data': data,
        'count': len(data)
    })


@app.route('/api/data/historical', methods=['GET'])
def get_historical():
    """Get historical data"""
    station_id = request.args.get('station_id', 'station_001')
    hours = int(request.args.get('hours', 24))
    
    data = api.get_historical_data(station_id, hours)
    
    return jsonify({
        'station_id': station_id,
        'hours': hours,
        'data': data,
        'count': len(data)
    })


@app.route('/api/data/hourly', methods=['GET'])
def get_hourly():
    """Get hourly aggregated data"""
    station_id = request.args.get('station_id')
    days = int(request.args.get('days', 7))
    
    conn = api.get_connection()
    cursor = conn.cursor()
    
    if station_id:
        cursor.execute('''
            SELECT * FROM hourly_aggregates
            WHERE station_id = ? 
                AND hour > datetime('now', ?)
            ORDER BY hour
        ''', (station_id, f'-{days} days'))
    else:
        cursor.execute('''
            SELECT * FROM hourly_aggregates
            WHERE hour > datetime('now', ?)
            ORDER BY hour
        ''', (f'-{days} days',))
    
    data = []
    for row in cursor.fetchall():
        data.append(dict(row))
    
    conn.close()
    
    return jsonify({
        'data': data,
        'count': len(data)
    })


@app.route('/api/predictions', methods=['GET'])
def get_predictions():
    """Get weather predictions"""
    station_id = request.args.get('station_id')
    limit = int(request.args.get('limit', 10))
    
    predictions = api.get_predictions(station_id, limit)
    
    return jsonify({
        'predictions': predictions,
        'count': len(predictions)
    })


@app.route('/api/alerts', methods=['GET'])
def get_alerts():
    """Get weather alerts"""
    acknowledged = request.args.get('acknowledged')
    limit = int(request.args.get('limit', 20))
    
    conn = api.get_connection()
    cursor = conn.cursor()
    
    query = 'SELECT * FROM weather_alerts'
    params = []
    
    if acknowledged is not None:
        query += ' WHERE acknowledged = ?'
        params.append(1 if acknowledged.lower() == 'true' else 0)
    
    query += ' ORDER BY triggered_at DESC LIMIT ?'
    params.append(limit)
    
    cursor.execute(query, params)
    
    alerts = []
    for row in cursor.fetchall():
        alerts.append(dict(row))
    
    conn.close()
    
    return jsonify({
        'alerts': alerts,
        'count': len(alerts)
    })


@app.route('/api/alerts/<int:alert_id>/acknowledge', methods=['POST'])
def acknowledge_alert(alert_id):
    """Acknowledge an alert"""
    data = request.get_json()
    acknowledged_by = data.get('acknowledged_by', 'system')
    
    conn = api.get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        UPDATE weather_alerts 
        SET acknowledged = 1,
            acknowledged_at = ?,
            acknowledged_by = ?
        WHERE id = ?
    ''', (datetime.now().isoformat(), acknowledged_by, alert_id))
    
    conn.commit()
    conn.close()
    
    return jsonify({'success': True, 'message': 'Alert acknowledged'})


@app.route('/api/system/health', methods=['GET'])
def system_health():
    """Get system health information"""
    health_data = api.get_system_health()
    return jsonify(health_data)


@app.route('/api/export/csv', methods=['GET'])
def export_csv():
    """Export data as CSV"""
    station_id = request.args.get('station_id')
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date', datetime.now().isoformat())
    
    conn = api.get_connection()
    
    query = '''
        SELECT 
            timestamp,
            station_id,
            temperature,
            humidity,
            pressure,
            wind_speed,
            rainfall,
            solar_radiation
        FROM weather_measurements
        WHERE 1=1
    '''
    
    params = []
    
    if station_id:
        query += ' AND station_id = ?'
        params.append(station_id)
    
    if start_date:
        query += ' AND timestamp >= ?'
        params.append(start_date)
    
    if end_date:
        query += ' AND timestamp <= ?'
        params.append(end_date)
    
    query += ' ORDER BY timestamp'
    
    import pandas as pd
    df = pd.read_sql_query(query, conn, params=params)
    conn.close()
    
    # Create CSV in memory
    from io import StringIO
    csv_buffer = StringIO()
    df.to_csv(csv_buffer, index=False)
    
    from flask import make_response
    response = make_response(csv_buffer.getvalue())
    response.headers['Content-Type'] = 'text/csv'
    response.headers['Content-Disposition'] = f'attachment; filename=weather_data_{station_id or "all"}.csv'
    
    return response


# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    logger.error(f"Internal error: {error}")
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    # Check if database exists
    if not Path(DB_PATH).exists():
        logger.error(f"Database not found: {DB_PATH}")
        logger.error("Please run db_setup.py first")
        sys.exit(1)
    
    # Run Flask app
    logger.info(f"Starting Weather Station API v{API_VERSION}")
    app.run(host='0.0.0.0', port=5000, debug=False)
```

### 6.2 Dashboard HTML Template

Create `scripts/api/templates/index.html`:
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Weather Station Dashboard</title>
    
    <!-- Chart.js -->
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    
    <!-- Bootstrap CSS -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    
    <!-- Font Awesome -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
    
    <style>
        :root {
            --primary-color: #2c3e50;
            --secondary-color: #3498db;
            --success-color: #27ae60;
            --warning-color: #f39c12;
            --danger-color: #e74c3c;
            --light-color: #ecf0f1;
            --dark-color: #2c3e50;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #f8f9fa;
        }
        
        .navbar {
            background: linear-gradient(135deg, var(--primary-color) 0%, var(--secondary-color) 100%);
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        
        .card {
            border: none;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            transition: transform 0.3s;
            margin-bottom: 20px;
        }
        
        .card:hover {
            transform: translateY(-5px);
        }
        
        .card-header {
            background-color: white;
            border-bottom: 2px solid var(--light-color);
            font-weight: 600;
        }
        
        .weather-value {
            font-size: 2rem;
            font-weight: bold;
            color: var(--primary-color);
        }
        
        .weather-unit {
            font-size: 1rem;
            color: #6c757d;
        }
        
        .station-card {
            border-left: 4px solid var(--secondary-color);
        }
        
        .alert-card {
            border-left: 4px solid var(--danger-color);
        }
        
        .prediction-card {
            border-left: 4px solid var(--success-color);
        }
        
        .chart-container {
            position: relative;
            height: 300px;
            width: 100%;
        }
        
        .status-indicator {
            display: inline-block;
            width: 10px;
            height: 10px;
            border-radius: 50%;
            margin-right: 5px;
        }
        
        .status-online {
            background-color: var(--success-color);
        }
        
        .status-offline {
            background-color: var(--danger-color);
        }
        
        .last-updated {
            font-size: 0.85rem;
            color: #6c757d;
        }
        
        .temperature-high {
            color: var(--danger-color);
        }
        
        .temperature-low {
            color: var(--secondary-color);
        }
        
        .rain-probability {
            color: var(--secondary-color);
        }
    </style>
</head>
<body>
    <!-- Navigation -->
    <nav class="navbar navbar-expand-lg navbar-dark">
        <div class="container">
            <a class="navbar-brand" href="#">
                <i class="fas fa-cloud-sun me-2"></i>
                Weather Station Dashboard
            </a>
            <div class="navbar-text">
                <span id="current-time" class="me-3"></span>
                <span class="badge bg-light text-dark" id="system-status">
                    <i class="fas fa-circle text-success"></i> System Online
                </span>
            </div>
        </div>
    </nav>

    <div class="container mt-4">
        <!-- System Status Row -->
        <div class="row mb-4">
            <div class="col-12">
                <div class="card">
                    <div class="card-header d-flex justify-content-between align-items-center">
                        <span>System Status</span>
                        <button class="btn btn-sm btn-outline-primary" onclick="refreshAll()">
                            <i class="fas fa-sync-alt"></i> Refresh
                        </button>
                    </div>
                    <div class="card-body">
                        <div class="row" id="system-status-cards">
                            <!-- Filled by JavaScript -->
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Main Content Row -->
        <div class="row">
            <!-- Left Column: Stations & Current Data -->
            <div class="col-lg-4">
                <!-- Weather Stations -->
                <div class="card station-card">
                    <div class="card-header">
                        <i class="fas fa-satellite-dish me-2"></i>Weather Stations
                    </div>
                    <div class="card-body">
                        <div id="stations-list">
                            <!-- Stations will be loaded here -->
                        </div>
                    </div>
                </div>

                <!-- Current Conditions -->
                <div class="card">
                    <div class="card-header">
                        <i class="fas fa-thermometer-half me-2"></i>Current Conditions
                    </div>
                    <div class="card-body">
                        <div id="current-conditions">
                            <!-- Current data will be loaded here -->
                        </div>
                    </div>
                </div>

                <!-- Recent Alerts -->
                <div class="card alert-card">
                    <div class="card-header">
                        <i class="fas fa-exclamation-triangle me-2"></i>Recent Alerts
                    </div>
                    <div class="card-body">
                        <div id="alerts-list">
                            <!-- Alerts will be loaded here -->
                        </div>
                    </div>
                </div>
            </div>

            <!-- Middle Column: Charts -->
            <div class="col-lg-5">
                <!-- Temperature Chart -->
                <div class="card">
                    <div class="card-header">
                        <i class="fas fa-chart-line me-2"></i>Temperature Trend (24h)
                    </div>
                    <div class="card-body">
                        <div class="chart-container">
                            <canvas id="temperatureChart"></canvas>
                        </div>
                    </div>
                </div>

                <!-- Multi-Sensor Chart -->
                <div class="card">
                    <div class="card-header">
                        <i class="fas fa-chart-bar me-2"></i>Sensor Readings
                        <select class="form-select form-select-sm w-auto float-end" id="chart-period" onchange="loadCharts()">
                            <option value="24">Last 24 Hours</option>
                            <option value="48">Last 48 Hours</option>
                            <option value="168">Last 7 Days</option>
                        </select>
                    </div>
                    <div class="card-body">
                        <div class="chart-container">
                            <canvas id="multiChart"></canvas>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Right Column: Predictions & Forecast -->
            <div class="col-lg-3">
                <!-- Weather Predictions -->
                <div class="card prediction-card">
                    <div class="card-header">
                        <i class="fas fa-brain me-2"></i>AI Predictions
                    </div>
                    <div class="card-body">
                        <div id="predictions">
                            <!-- Predictions will be loaded here -->
                        </div>
                    </div>
                </div>

                <!-- Forecast -->
                <div class="card">
                    <div class="card-header">
                        <i class="fas fa-cloud-sun-rain me-2"></i>6-Hour Forecast
                    </div>
                    <div class="card-body">
                        <div id="forecast">
                            <!-- Forecast will be loaded here -->
                        </div>
                    </div>
                </div>

                <!-- System Information -->
                <div class="card">
                    <div class="card-header">
                        <i class="fas fa-info-circle me-2"></i>System Info
                    </div>
                    <div class="card-body">
                        <div id="system-info">
                            <!-- System info will be loaded here -->
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Footer -->
        <footer class="mt-4 text-center text-muted">
            <p class="mb-0">
                Weather Station Server v1.0 | 
                Raspberry Pi 5 | 
                Last Updated: <span id="last-updated">--</span>
            </p>
            <p class="small">
                Data updates every 30 seconds | Predictions update hourly
            </p>
        </footer>
    </div>

    <!-- JavaScript -->
    <script>
        // Global variables
        let currentStation = 'station_001';
        let charts = {};
        let updateInterval;

        // Initialize on page load
        document.addEventListener('DOMContentLoaded', function() {
            updateTime();
            loadAllData();
            startAutoRefresh();
        });

        // Update current time
        function updateTime() {
            const now = new Date();
            document.getElementById('current-time').textContent = 
                now.toLocaleTimeString('en-US', { 
                    hour12: true,
                    hour: '2-digit',
                    minute: '2-digit',
                    second: '2-digit'
                });
        }

        // Load all data
        async function loadAllData() {
            try {
                await Promise.all([
                    loadSystemStatus(),
                    loadStations(),
                    loadCurrentConditions(),
                    loadAlerts(),
                    loadPredictions(),
                    loadCharts(),
                    loadSystemInfo()
                ]);
                
                updateLastUpdated();
            } catch (error) {
                console.error('Error loading data:', error);
            }
        }

        // Load system status
        async function loadSystemStatus() {
            const response = await fetch('/api/system/health');
            const data = await response.json();
            
            const statusHtml = `
                <div class="col-md-3">
                    <div class="text-center">
                        <h6>Database</h6>
                        <div class="weather-value">${data.statistics.total_measurements.toLocaleString()}</div>
                        <small class="text-muted">Measurements</small>
                    </div>
                </div>
                <div class="col-md-3">
                    <div class="text-center">
                        <h6>Active Stations</h6>
                        <div class="weather-value">${data.statistics.active_stations}</div>
                        <small class="text-muted">Connected</small>
                    </div>
                </div>
                <div class="col-md-3">
                    <div class="text-center">
                        <h6>System Load</h6>
                        <div class="weather-value">${data.metrics.cpu_percent ? data.metrics.cpu_percent.toFixed(1) : '--'}%</div>
                        <small class="text-muted">CPU Usage</small>
                    </div>
                </div>
                <div class="col-md-3">
                    <div class="text-center">
                        <h6>Active Alerts</h6>
                        <div class="weather-value ${data.alerts.length > 0 ? 'text-danger' : ''}">${data.alerts.length}</div>
                        <small class="text-muted">Unacknowledged</small>
                    </div>
                </div>
            `;
            
            document.getElementById('system-status-cards').innerHTML = statusHtml;
        }

        // Load weather stations
        async function loadStations() {
            const response = await fetch('/api/stations');
            const data = await response.json();
            
            let stationsHtml = '';
            data.stations.forEach(station => {
                const lastSeen = station.last_seen ? new Date(station.last_seen) : null;
                const isOnline = lastSeen && (new Date() - lastSeen) < 5 * 60 * 1000; // 5 minutes
                
                stationsHtml += `
                    <div class="station-item mb-2 p-2 border rounded ${isOnline ? 'bg-light' : ''}" 
                         onclick="selectStation('${station.station_id}')"
                         style="cursor: pointer;">
                        <div class="d-flex justify-content-between align-items-center">
                            <div>
                                <span class="status-indicator ${isOnline ? 'status-online' : 'status-offline'}"></span>
                                <strong>${station.name}</strong>
                            </div>
                            <span class="badge ${isOnline ? 'bg-success' : 'bg-secondary'}">
                                ${isOnline ? 'Online' : 'Offline'}
                            </span>
                        </div>
                        <small class="text-muted">${station.location || 'Unknown location'}</small>
                        ${lastSeen ? `<div class="last-updated">Last seen: ${formatTime(lastSeen)}</div>` : ''}
                    </div>
                `;
            });
            
            document.getElementById('stations-list').innerHTML = stationsHtml;
        }

        // Load current conditions
        async function loadCurrentConditions() {
            const response = await fetch(`/api/data/latest?station_id=${currentStation}`);
            const data = await response.json();
            
            if (data.data.length > 0) {
                const latest = data.data[0];
                
                const conditionsHtml = `
                    <div class="text-center">
                        <h4>${latest.station_name || currentStation}</h4>
                        <div class="weather-value temperature-high">${latest.temperature ? latest.temperature.toFixed(1) : '--'}</div>
                        <div class="weather-unit">°C</div>
                        
                        <div class="row mt-3">
                            <div class="col-6">
                                <div class="mb-2">
                                    <i class="fas fa-tint text-primary"></i>
                                    <div class="small">Humidity</div>
                                    <strong>${latest.humidity ? latest.humidity.toFixed(1) : '--'}%</strong>
                                </div>
                            </div>
                            <div class="col-6">
                                <div class="mb-2">
                                    <i class="fas fa-wind text-info"></i>
                                    <div class="small">Wind Speed</div>
                                    <strong>${latest.wind_speed ? latest.wind_speed.toFixed(1) : '--'} m/s</strong>
                                </div>
                            </div>
                            <div class="col-6">
                                <div class="mb-2">
                                    <i class="fas fa-compress-alt text-secondary"></i>
                                    <div class="small">Pressure</div>
                                    <strong>${latest.pressure ? latest.pressure.toFixed(1) : '--'} hPa</strong>
                                </div>
                            </div>
                            <div class="col-6">
                                <div class="mb-2">
                                    <i class="fas fa-cloud-rain text-info"></i>
                                    <div class="small">Rainfall</div>
                                    <strong>${latest.rainfall ? latest.rainfall.toFixed(1) : '--'} mm</strong>
                                </div>
                            </div>
                        </div>
                        
                        <div class="mt-2 last-updated">
                            Updated: ${formatTime(new Date(latest.timestamp))}
                        </div>
                    </div>
                `;
                
                document.getElementById('current-conditions').innerHTML = conditionsHtml;
            }
        }

        // Load alerts
        async function loadAlerts() {
            const response = await fetch('/api/alerts?acknowledged=false&limit=5');
            const data = await response.json();
            
            let alertsHtml = '';
            if (data.alerts.length === 0) {
                alertsHtml = '<div class="text-center text-muted">No active alerts</div>';
            } else {
                data.alerts.forEach(alert => {
                    const alertClass = {
                        'CRITICAL': 'danger',
                        'WARNING': 'warning',
                        'INFO': 'info'
                    }[alert.alert_level] || 'secondary';
                    
                    alertsHtml += `
                        <div class="alert alert-${alertClass} py-2 mb-2">
                            <div class="d-flex justify-content-between align-items-start">
                                <div>
                                    <strong>${alert.alert_type.replace('_', ' ')}</strong>
                                    <div class="small">${alert.message}</div>
                                </div>
                                <small class="text-nowrap">${formatTime(new Date(alert.triggered_at))}</small>
                            </div>
                        </div>
                    `;
                });
            }
            
            document.getElementById('alerts-list').innerHTML = alertsHtml;
        }

        // Load predictions
        async function loadPredictions() {
            const response = await fetch(`/api/predictions?station_id=${currentStation}&limit=3`);
            const data = await response.json();
            
            let predictionsHtml = '';
            if (data.predictions.length === 0) {
                predictionsHtml = '<div class="text-center text-muted">No predictions available</div>';
            } else {
                data.predictions.forEach(pred => {
                    if (pred.predicted_temperature !== null) {
                        predictionsHtml += `
                            <div class="prediction-item mb-3 p-2 border rounded">
                                <div class="d-flex justify-content-between">
                                    <strong>Temperature</strong>
                                    <span class="badge bg-primary">${pred.forecast_horizon}h ahead</span>
                                </div>
                                <div class="weather-value">${pred.predicted_temperature.toFixed(1)}°C</div>
                                <div class="small text-muted">
                                    Confidence: ${pred.temp_confidence_low.toFixed(1)}°C - ${pred.temp_confidence_high.toFixed(1)}°C
                                </div>
                                <div class="last-updated">Predicted at: ${formatTime(new Date(pred.prediction_time))}</div>
                            </div>
                        `;
                    } else if (pred.predicted_rainfall !== null) {
                        const rainProb = pred.predicted_rainfall * 100;
                        predictionsHtml += `
                            <div class="prediction-item mb-3 p-2 border rounded">
                                <div class="d-flex justify-content-between">
                                    <strong>Rainfall</strong>
                                    <span class="badge bg-primary">${pred.forecast_horizon}h ahead</span>
                                </div>
                                <div class="weather-value rain-probability">${rainProb.toFixed(0)}%</div>
                                <div class="small text-muted">
                                    ${rainProb > 50 ? 'Likely to rain' : 'Unlikely to rain'}
                                </div>
                                <div class="last-updated">Predicted at: ${formatTime(new Date(pred.prediction_time))}</div>
                            </div>
                        `;
                    }
                });
            }
            
            document.getElementById('predictions').innerHTML = predictionsHtml;
        }

        // Load charts
        async function loadCharts() {
            const period = document.getElementById('chart-period').value;
            
            // Load historical data for charts
            const response = await fetch(`/api/data/historical?station_id=${currentStation}&hours=${period}`);
            const data = await response.json();
            
            if (data.data.length > 0) {
                // Prepare data for charts
                const timestamps = data.data.map(d => new Date(d.timestamp));
                const temperatures = data.data.map(d => d.temperature);
                const humidities = data.data.map(d => d.humidity);
                const pressures = data.data.map(d => d.pressure);
                
                // Update or create temperature chart
                updateChart('temperatureChart', {
                    labels: timestamps.map(t => t.toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'})),
                    datasets: [{
                        label: 'Temperature (°C)',
                        data: temperatures,
                        borderColor: 'rgb(255, 99, 132)',
                        backgroundColor: 'rgba(255, 99, 132, 0.1)',
                        tension: 0.4
                    }]
                });
                
                // Update or create multi-sensor chart
                updateChart('multiChart', {
                    labels: timestamps.map(t => t.toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'})),
                    datasets: [
                        {
                            label: 'Temperature (°C)',
                            data: temperatures,
                            borderColor: 'rgb(255, 99, 132)',
                            yAxisID: 'y',
                            tension: 0.4
                        },
                        {
                            label: 'Humidity (%)',
                            data: humidities,
                            borderColor: 'rgb(54, 162, 235)',
                            yAxisID: 'y1',
                            tension: 0.4
                        },
                        {
                            label: 'Pressure (hPa)',
                            data: pressures,
                            borderColor: 'rgb(75, 192, 192)',
                            yAxisID: 'y2',
                            tension: 0.4
                        }
                    ]
                });
            }
        }

        // Load system info
        async function loadSystemInfo() {
            const response = await fetch('/api/health');
            const data = await response.json();
            
            const infoHtml = `
                <div class="small">
                    <div class="d-flex justify-content-between mb-1">
                        <span>API Version:</span>
                        <span>${data.version}</span>
                    </div>
                    <div class="d-flex justify-content-between mb-1">
                        <span>Status:</span>
                        <span class="text-success">${data.status}</span>
                    </div>
                    <div class="d-flex justify-content-between mb-1">
                        <span>Uptime:</span>
                        <span>Calculating...</span>
                    </div>
                    <div class="d-flex justify-content-between">
                        <span>Last Check:</span>
                        <span>${formatTime(new Date(data.timestamp))}</span>
                    </div>
                </div>
            `;
            
            document.getElementById('system-info').innerHTML = infoHtml;
        }

        // Helper function to update or create chart
        function updateChart(canvasId, chartData) {
            const ctx = document.getElementById(canvasId).getContext('2d');
            
            if (charts[canvasId]) {
                charts[canvasId].data = chartData;
                charts[canvasId].update();
            } else {
                let config = {
                    type: 'line',
                    data: chartData,
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        plugins: {
                            legend: {
                                position: 'top',
                            }
                        },
                        scales: {
                            x: {
                                ticks: {
                                    maxRotation: 0
                                }
                            }
                        }
                    }
                };
                
                // Multi-axis configuration for multiChart
                if (canvasId === 'multiChart') {
                    config.options.scales = {
                        x: {
                            ticks: {
                                maxRotation: 0
                            }
                        },
                        y: {
                            type: 'linear',
                            display: true,
                            position: 'left',
                            title: {
                                display: true,
                                text: 'Temperature (°C)'
                            }
                        },
                        y1: {
                            type: 'linear',
                            display: true,
                            position: 'right',
                            title: {
                                display: true,
                                text: 'Humidity (%)'
                            },
                            grid: {
                                drawOnChartArea: false
                            }
                        },
                        y2: {
                            type: 'linear',
                            display: false
                        }
                    };
                }
                
                charts[canvasId] = new Chart(ctx, config);
            }
        }

        // Helper function to format time
        function formatTime(date) {
            if (!date) return '--';
            
            const now = new Date();
            const diffMs = now - date;
            const diffMins = Math.floor(diffMs / 60000);
            
            if (diffMins < 1) return 'Just now';
            if (diffMins < 60) return `${diffMins}m ago`;
            
            return date.toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'});
        }

        // Select station
        function selectStation(stationId) {
            currentStation = stationId;
            loadCurrentConditions();
            loadPredictions();
            loadCharts();
        }

        // Refresh all data
        function refreshAll() {
            loadAllData();
        }

        // Start auto-refresh
        function startAutoRefresh() {
            // Update time every second
            setInterval(updateTime, 1000);
            
            // Update data every 30 seconds
            updateInterval = setInterval(loadAllData, 30000);
        }

        // Update last updated timestamp
        function updateLastUpdated() {
            document.getElementById('last-updated').textContent = 
                new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit', second:'2-digit'});
        }

        // Stop auto-refresh (for debugging)
        function stopAutoRefresh() {
            if (updateInterval) {
                clearInterval(updateInterval);
            }
        }
    </script>
</body>
</html>
```

### Phase 7: Systemd Services

7.1 Create Service Files

Create `/etc/systemd/system/weather-mqtt.service`:
```ini
[Unit]
Description=Weather Station MQTT Processor
After=network.target mosquitto.service
Wants=network-online.target
Requires=mosquitto.service

[Service]
Type=simple
User=weather
Group=weather
WorkingDirectory=/opt/weather-station
Environment=PYTHONPATH=/opt/weather-station
Environment=PYTHONUNBUFFERED=1
ExecStart=/usr/bin/python3 /opt/weather-station/scripts/mqtt/subscriber.py
Restart=always
RestartSec=10
StandardOutput=journal
StandardError=journal

# Resource limits to prevent degradation
CPUQuota=80%
MemoryMax=400M
IOWeight=100

# Security
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=strict
ReadWritePaths=/opt/weather-station/data /opt/weather-station/logs

[Install]
WantedBy=multi-user.target
```
Create `/etc/systemd/system/weather-api.service`:
```ini
[Unit]
Description=Weather Station API Service
After=network.target weather-mqtt.service
Wants=network-online.target

[Service]
Type=simple
User=weather
Group=weather
WorkingDirectory=/opt/weather-station
Environment=PYTHONPATH=/opt/weather-station
Environment=FLASK_ENV=production
ExecStart=/usr/bin/python3 /opt/weather-station/scripts/api/app.py
Restart=always
RestartSec=30
StandardOutput=journal
StandardError=journal

# Resource limits
CPUQuota=60%
MemoryMax=300M
IOWeight=100

# Security
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=strict
ReadWritePaths=/opt/weather-station/data /opt/weather-station/logs

[Install]
WantedBy=multi-user.target
```
7.2 Enable Services
```bash
sudo systemctl daemon-reload
sudo systemctl enable weather-mqtt
sudo systemctl enable weather-api
sudo systemctl enable weather-predictor

sudo systemctl start weather-mqtt
sudo systemctl start weather-api
```
### Phase 8: Monitoring & Maintenance

8.1 Health Monitoring Script

Create `scripts/monitoring/health_check.py`:
```python
#!/usr/bin/env python3
"""
Health Monitoring for Weather Station
Checks all components and sends alerts if issues detected
"""

import sqlite3
import paho.mqtt.client as mqtt
import requests
import logging
from datetime import datetime, timedelta
import json
import sys
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('/opt/weather-station/logs/health.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class HealthMonitor:
    def __init__(self):
        self.db_path = '/opt/weather-station/data/database/weather.db'
        self.results = {
            'timestamp': datetime.now().isoformat(),
            'status': 'healthy',
            'checks': {}
        }
    
    def check_database(self):
        """Check database connectivity and data freshness"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Check if database is accessible
            cursor.execute('SELECT 1')
            
            # Check data freshness
            cursor.execute('''
                SELECT MAX(timestamp) as latest_reading,
                       COUNT(*) as total_records
                FROM weather_measurements
            ''')
            
            result = cursor.fetchone()
            conn.close()
            
            if result and result[0]:
                latest_time = datetime.fromisoformat(result[0].replace('Z', '+00:00'))
                age_minutes = (datetime.now() - latest_time).total_seconds() / 60
                
                is_healthy = age_minutes < 15  # Data should be less than 15 minutes old
                
                self.results['checks']['database'] = {
                    'status': 'healthy' if is_healthy else 'warning',
                    'latest_reading': result[0],
                    'age_minutes': round(age_minutes, 1),
                    'total_records': result[1]
                }
                
                if age_minutes > 30:
                    self.results['status'] = 'degraded'
                    
            else:
                self.results['checks']['database'] = {
                    'status': 'error',
                    'message': 'No data found'
                }
                self.results['status'] = 'unhealthy'
                
        except Exception as e:
            self.results['checks']['database'] = {
                'status': 'error',
                'message': str(e)
            }
            self.results['status'] = 'unhealthy'
    
    def check_mqtt(self):
        """Check MQTT broker connectivity"""
        try:
            client = mqtt.Client()
            client.connect('localhost', 1883, 5)
            client.disconnect()
            
            self.results['checks']['mqtt'] = {
                'status': 'healthy',
                'message': 'Broker is reachable'
            }
            
        except Exception as e:
            self.results['checks']['mqtt'] = {
                'status': 'error',
                'message': str(e)
            }
            self.results['status'] = 'unhealthy'
    
    def check_api(self):
        """Check API service"""
        try:
            response = requests.get('http://localhost:5000/api/health', timeout=5)
            if response.status_code == 200:
                self.results['checks']['api'] = {
                    'status': 'healthy',
                    'response_time': response.elapsed.total_seconds(),
                    'version': response.json().get('version', 'unknown')
                }
            else:
                self.results['checks']['api'] = {
                    'status': 'error',
                    'message': f'HTTP {response.status_code}'
                }
                self.results['status'] = 'unhealthy'
                
        except Exception as e:
            self.results['checks']['api'] = {
                'status': 'error',
                'message': str(e)
            }
            self.results['status'] = 'unhealthy'
    
    def check_system_services(self):
        """Check systemd services"""
        import subprocess
        
        services = ['weather-mqtt', 'weather-api', 'weather-predictor', 'mosquitto']
        
        for service in services:
            try:
                result = subprocess.run(
                    ['systemctl', 'is-active', service],
                    capture_output=True,
                    text=True,
                    timeout=5
                )
                
                is_active = result.stdout.strip() == 'active'
                
                self.results['checks'][f'service_{service}'] = {
                    'status': 'healthy' if is_active else 'error',
                    'active': is_active,
                    'output': result.stdout.strip()
                }
                
                if not is_active:
                    self.results['status'] = 'degraded' if self.results['status'] == 'healthy' else 'unhealthy'
                    
            except Exception as e:
                self.results['checks'][f'service_{service}'] = {
                    'status': 'error',
                    'message': str(e)
                }
                self.results['status'] = 'unhealthy'
    
    def check_disk_space(self):
        """Check available disk space"""
        import shutil
        
        try:
            total, used, free = shutil.disk_usage('/')
            free_gb = free / (2**30)
            free_percent = (free / total) * 100
            
            is_healthy = free_gb > 1  # At least 1GB free
            
            self.results['checks']['disk'] = {
                'status': 'healthy' if is_healthy else 'warning',
                'free_gb': round(free_gb, 2),
                'free_percent': round(free_percent, 1),
                'total_gb': round(total / (2**30), 2)
            }
            
            if free_gb < 0.5:  # Less than 500MB free
                self.results['status'] = 'critical'
                
        except Exception as e:
            self.results['checks']['disk'] = {
                'status': 'error',
                'message': str(e)
            }
    
    def check_system_load(self):
        """Check system load and temperature"""
        import psutil
        import subprocess
        
        try:
            # CPU load
            cpu_percent = psutil.cpu_percent(interval=1)
            
            # Memory usage
            memory = psutil.virtual_memory()
            
            # CPU temperature (Raspberry Pi specific)
            temp = None
            try:
                result = subprocess.run(
                    ['vcgencmd', 'measure_temp'],
                    capture_output=True,
                    text=True,
                    timeout=5
                )
                if result.returncode == 0:
                    temp_str = result.stdout.strip()
                    temp = float(temp_str.split('=')[1].split("'")[0])
            except:
                pass
            
            # Evaluate health
            cpu_healthy = cpu_percent < 80
            mem_healthy = memory.percent < 85
            temp_healthy = temp is None or temp < 75
            
            overall_healthy = cpu_healthy and mem_healthy and temp_healthy
            
            self.results['checks']['system'] = {
                'status': 'healthy' if overall_healthy else 'warning',
                'cpu_percent': round(cpu_percent, 1),
                'memory_percent': round(memory.percent, 1),
                'temperature': temp,
                'load_1min': psutil.getloadavg()[0] if hasattr(psutil, 'getloadavg') else None
            }
            
            if cpu_percent > 95 or (temp and temp > 80):
                self.results['status'] = 'critical'
                
        except Exception as e:
            self.results['checks']['system'] = {
                'status': 'error',
                'message': str(e)
            }
    
    def store_health_check(self):
        """Store health check results in database"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO system_metrics 
                (timestamp, cpu_percent, memory_percent, disk_percent, temperature)
                VALUES (?, ?, ?, ?, ?)
            ''', (
                self.results['timestamp'],
                self.results['checks'].get('system', {}).get('cpu_percent'),
                self.results['checks'].get('system', {}).get('memory_percent'),
                self.results['checks'].get('disk', {}).get('free_percent'),
                self.results['checks'].get('system', {}).get('temperature')
            ))
            
            conn.commit()
            conn.close()
            
        except Exception as e:
            logger.error(f"Failed to store health check: {e}")
    
    def send_alerts(self):
        """Send alerts if system is unhealthy"""
        if self.results['status'] in ['degraded', 'unhealthy', 'critical']:
            # Store alert in database
            try:
                conn = sqlite3.connect(self.db_path)
                cursor = conn.cursor()
                
                alert_message = f"System health check failed: {self.results['status']}"
                
                cursor.execute('''
                    INSERT INTO weather_alerts 
                    (alert_type, alert_level, message)
                    VALUES (?, ?, ?)
                ''', (
                    'SYSTEM_HEALTH',
                    'CRITICAL' if self.results['status'] == 'critical' else 'WARNING',
                    alert_message
                ))
                
                conn.commit()
                conn.close()
                
                logger.warning(f"Health alert generated: {alert_message}")
                
            except Exception as e:
                logger.error(f"Failed to store alert: {e}")
    
    def run_all_checks(self):
        """Run all health checks"""
        logger.info("Running health checks...")
        
        self.check_database()
        self.check_mqtt()
        self.check_api()
        self.check_system_services()
        self.check_disk_space()
        self.check_system_load()
        
        self.store_health_check()
        self.send_alerts()
        
        # Log results
        healthy_checks = sum(1 for check in self.results['checks'].values() 
                           if check.get('status') == 'healthy')
        total_checks = len(self.results['checks'])
        
        logger.info(f"Health check completed: {healthy_checks}/{total_checks} checks passed")
        logger.info(f"Overall status: {self.results['status']}")
        
        return self.results


def main():
    """Main function"""
    monitor = HealthMonitor()
    results = monitor.run_all_checks()
    
    # Print summary for cron job logging
    print(f"Health check at {results['timestamp']}: {results['status']}")
    
    # Exit with code based on status
    if results['status'] == 'critical':
        sys.exit(2)
    elif results['status'] in ['unhealthy', 'degraded']:
        sys.exit(1)
    else:
        sys.exit(0)


if __name__ == "__main__":
    main()
```
### Complete Setup Script

Create `setup.sh` at project root:
```bash
#!/bin/bash
# Complete Weather Station Setup Script
# Run with: sudo bash setup.sh

set -e

echo "========================================="
echo "Weather Station Server Setup"
echo "========================================="

# Check if running as root
if [ "$EUID" -ne 0 ]; then 
    echo "Please run as root (use sudo)"
    exit 1
fi

# Step 1: System Optimization
echo "[1/8] Running system optimization..."
bash scripts/setup/01-system-optimization.sh

# Step 2: MQTT Setup
echo "[2/8] Setting up MQTT broker..."
bash scripts/setup/02-mqtt-setup.sh

# Step 3: Python Environment
echo "[3/8] Setting up Python environment..."
bash scripts/setup/03-python-setup.sh

# Step 4: Database Setup
echo "[4/8] Setting up database..."
python3 scripts/database/db_setup.py

# Step 5: Install Python Dependencies
echo "[5/8] Installing Python dependencies..."
cd /opt/weather-station
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

# Step 6: Systemd Services
echo "[6/8] Setting up system services..."
bash scripts/setup/04-services-setup.sh

# Step 7: Train Initial Models
echo "[7/8] Training initial LSTM models..."
python3 scripts/models/train_lstm.py

# Step 8: Final Configuration
echo "[8/8] Final configuration..."
# Set permissions
chown -R weather:weather /opt/weather-station
chmod 755 /opt/weather-station/scripts/*.py

# Start services
systemctl start weather-mqtt
systemctl start weather-api
systemctl start weather-predictor

echo "========================================="
echo "Setup Complete!"
echo "========================================="
echo ""
echo "Access your dashboard at: http://$(hostname -I | awk '{print $1}'):5000"
echo ""
echo "Services:"
echo "  MQTT Broker:       systemctl status mosquitto"
echo "  Data Processor:    systemctl status weather-mqtt"
echo "  Web API:           systemctl status weather-api"
echo "  Predictor:         systemctl status weather-predictor"
echo ""
echo "Logs:"
echo "  Data Processor:    tail -f /opt/weather-station/logs/mqtt_processor.log"
echo "  API:               journalctl -u weather-api -f"
echo "  System:            tail -f /opt/weather-station/logs/health.log"
echo ""
echo "Test MQTT:"
echo "  mosquitto_pub -h localhost -u weather_station -P [see config file] \\"
echo "    -t 'weather/station/station_001/data' \\"
echo "    -m '{\"station_id\":\"station_001\",\"temperature\":25.5,\"humidity\":60}'"
echo ""
echo "Configuration file with MQTT password:"
echo "  /opt/weather-station/config/mqtt_credentials.env"
echo "========================================="
```

## 📚 Documentation Files

API Documentation (docs/API.md)
```markdown
# Weather Station API Documentation

## Base URL
`http://your-pi-ip:5000/api`

## Authentication
No authentication required for read endpoints.

## Endpoints

### Health Check
```
GET /api/health
```
Returns system health status.
### Stations
```
```
GET /api/stations/{station_id}
Get specific station details.

### Weather Data
```
GET /api/data/latest?station_id={station_id}
```
Get latest measurements (optional station filter).
```
GET /api/data/latest?station_id={station_id}
```
Get latest measurements (optional station filter).
```
GET /api/data/historical?station_id={station_id}&hours={24}
```
Get historical data for specified period.
```
GET /api/data/hourly?station_id={station_id}&days={7}
```
Get hourly aggregated data.

### Predictions
```
GET /api/predictions?station_id={station_id}&limit={10}
```
Get weather predictions.

### Alerts
```
GET /api/alerts?acknowledged={false}&limit={20}
```
Get weather alerts.
```
POST /api/alerts/{alert_id}/acknowledge
{
"acknowledged_by": "user"
}
```
Acknowledge an alert.

### System
```
GET /api/system/health
```
Get system health metrics.

### Export
```
GET /api/export/csv?station_id={id}&start_date={date}&end_date={date}
```
Export data as CSV.

## Data Format
All timestamps are in ISO 8601 format.
All measurements use metric units.
```

## Deployment Guide (docs/DEPLOYMENT.md)

```markdown
# Deployment Guide

## Prerequisites
- Raspberry Pi 5 with Raspberry Pi OS (64-bit)
- Network connection
- At least 16GB storage
- Python 3.9+

## Quick Deployment
1. Clone the repository:
```bash
sudo mkdir -p /opt/weather-station
sudo chown -R $USER:$USER /opt/weather-station
cd /opt/weather-station
git clone [repository-url] .
```
`