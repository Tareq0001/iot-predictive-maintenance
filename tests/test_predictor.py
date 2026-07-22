from src.predictor.consumer import Predictor

def test_predictor():
    predictor = Predictor()
    
    # Normal data
    assert not predictor.predict({'temperature': 50.0, 'vibration': 2.0})
    
    # Extreme data (failure guaranteed by heuristic)
    assert predictor.predict({'temperature': 80.0, 'vibration': 9.0})
