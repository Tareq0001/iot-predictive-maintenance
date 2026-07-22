# IoT Predictive Maintenance

This project simulates streaming data from IoT sensors attached to industrial machinery and uses an AI model (simulated via logic thresholds in this MVP) to predict when the machine will fail.

## Concept
1. `simulator.py`: Generates mock temperature and vibration data.
2. `model.py`: Consumes the data and predicts maintenance needs.

## How to run
```bash
python model.py
```
