from src.simulator.producer import SensorSimulator

def test_generate_reading():
    sim = SensorSimulator()
    reading = sim.generate_reading()
    assert 'temperature' in reading
    assert 'vibration' in reading
    assert 'timestamp' in reading
    assert 20.0 <= reading['temperature'] <= 80.0
    assert 0.0 <= reading['vibration'] <= 10.0
