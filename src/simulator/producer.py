import time
import random
import logging
from typing import Dict, Any

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class SensorSimulator:
    """Simulates IoT sensor data generation."""
    
    def __init__(self, interval: float = 1.0):
        self.interval = interval
        self.running = False
        
    def generate_reading(self) -> Dict[str, Any]:
        """Generates a single sensor reading."""
        return {
            'temperature': random.uniform(20.0, 80.0),
            'vibration': random.uniform(0.0, 10.0),
            'timestamp': time.time()
        }
        
    def run(self):
        """Runs the simulator continuously."""
        self.running = True
        logger.info(f"Starting sensor simulator with {self.interval}s interval.")
        try:
            while self.running:
                data = self.generate_reading()
                logger.info(f"Generated reading: {data}")
                time.sleep(self.interval)
        except KeyboardInterrupt:
            self.stop()
            
    def stop(self):
        """Stops the simulator."""
        self.running = False
        logger.info("Simulator stopped.")

if __name__ == "__main__":
    sim = SensorSimulator(interval=1.0)
    sim.run()
