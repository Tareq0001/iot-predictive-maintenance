# IoT Predictive Maintenance 🔧📡

[![CI](https://github.com/USERNAME/iot-predictive-maintenance/actions/workflows/ci.yml/badge.svg)](https://github.com/USERNAME/iot-predictive-maintenance/actions/workflows/ci.yml)
[![Python 3.10](https://img.shields.io/badge/python-3.10-blue.svg)](https://www.python.org/downloads/release/python-3100/)

A robust, enterprise-grade IoT predictive maintenance pipeline. Simulates IoT sensor data and applies Machine Learning to predict maintenance needs.

## Architecture 🏛️

```mermaid
graph LR
    A[IoT Sensor Simulator] -->|Data Stream| B(Message Broker)
    B --> C{ML Predictor}
    C -->|Normal| D[Dashboard]
    C -->|Anomaly| E[Alert System]
```

## Features ✨
- **Modular Design**: Separated producer and consumer patterns.
- **Type-safe**: Strongly typed Python code using `typing`.
- **Test-driven**: Comprehensive test coverage using `pytest`.
- **CI/CD Ready**: Automated testing with GitHub Actions.

## Getting Started 🚀

### 1. Clone the repository
```bash
git clone https://github.com/USERNAME/iot-predictive-maintenance.git
cd iot-predictive-maintenance
```

### 2. Setup Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configuration
Copy the sample environment file:
```bash
cp .env.example .env
```

### 4. Run the Pipeline
Terminal 1 - Start the Simulator:
```bash
python -m src.simulator.producer
```

Terminal 2 - Start the Predictor:
```bash
python -m src.predictor.consumer
```

## Running Tests 🧪
```bash
pytest tests/
```

## License 📄
MIT License
