import numpy as np

class WakeWordDetector:
    def __init__(self, threshold=0.5):
        """
        Initializes the wake word detector model.
        Following Milestone 1: we load the neural network ONCE here and keep it in RAM.
        """
        self.threshold = threshold
        
        try:
            import openwakeword
            from openwakeword.model import Model
            openwakeword.utils.download_models()
            
            # This loads the OpenWakeWord model into memory.
            # Usually expects a model path or a string if it's standard, e.g. "hey_jarvis", "alexa"
            # Here we just pass "hey_jarvis" as a placeholder for the wakeword name.
            self.model = Model(wakeword_models=['hey_jarvis'], inference_framework='onnx')
            self.has_real_model = True
        except ImportError:
            self.has_real_model = False
            self.dummy_score = 0.0

    def detect(self, audio_chunk: np.ndarray):
        """
        Takes a 1D NumPy array representing an audio chunk (e.g. 1600 samples).
        Returns a dictionary or a boolean indicating if the wake word was detected,
        along with the raw score for observability.
        """
        score = 0.0
        
        if self.has_real_model:
            # Predict returns a dictionary of model names and their scores
            prediction = self.model.predict(audio_chunk)
            
            # Find the score for 'hey_jarvis' or default to max score
            for model_name, preds in prediction.items():
                if "jarvis" in model_name.lower():
                    score = preds
                score = max(score, preds)
        else:
            # Dummy logic for observability if openwakeword isn't installed
            print("Open wakeword not installed")
            
        is_detected = score > self.threshold
        return is_detected, score

    def reset(self):
        """
        Resets the internal buffer of the model. 
        Critical to call this after a wake word is detected so it doesn't trigger multiple times in a row down the pipeline!
        """
        if self.has_real_model:
            self.model.reset()
