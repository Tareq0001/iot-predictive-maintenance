import time
import random

def generate_sensor_data():
    """Simulates temperature and vibration data from a machine."""
    temp = round(random.uniform(60.0, 110.0), 2)  # Normal ~70, High > 95
    vibration = round(random.uniform(0.5, 5.0), 2) # Normal ~1.0, High > 3.5
    return {"temperature": temp, "vibration": vibration}

if __name__ == "__main__":
    print("Starting IoT Sensor Simulator...")
    print("Publishing data (Press Ctrl+C to stop)")
    try:
        while True:
            data = generate_sensor_data()
            print(f"[Sensor Payload] {data}")
            time.sleep(2)
    except KeyboardInterrupt:
        print("\nSimulator stopped.")
