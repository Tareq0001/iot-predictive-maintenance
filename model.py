from simulator import generate_sensor_data
import time

def predict_failure(sensor_data):
    """
    Mock AI Model:
    In reality, you would use a trained Scikit-learn or TensorFlow model here.
    We simulate anomaly detection based on simple thresholds.
    """
    temp = sensor_data["temperature"]
    vib = sensor_data["vibration"]
    
    risk_score = 0
    if temp > 95.0: risk_score += 50
    if vib > 3.5: risk_score += 50
    
    if risk_score >= 100:
        return "CRITICAL: Imminent Failure Detected! Shutting down..."
    elif risk_score >= 50:
        return "WARNING: High risk of failure. Maintenance required soon."
    else:
        return "STATUS: Normal operations."

if __name__ == "__main__":
    print("Starting Predictive Maintenance Monitor...")
    print("Waiting for sensor data...")
    try:
        for _ in range(10): # Run for 10 iterations
            data = generate_sensor_data()
            print(f"\nIncoming Data: {data}")
            prediction = predict_failure(data)
            print(f"AI Prediction: {prediction}")
            time.sleep(2)
    except KeyboardInterrupt:
        print("\nMonitor stopped.")
