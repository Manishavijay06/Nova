import numpy as np

class SpeechTranscriber:
    def __init__(self):
        """
        Initializes the Speech-to-Text engine.
        Responsibility: Run inference on audio data to extract text.
        """
        import os
        os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"
        
        try:
            from faster_whisper import WhisperModel
            print("Loading Whisper model into memory... (This might download the model on first run)")
            # "tiny.en" is extremely fast and good enough for commands
            self.model = WhisperModel("tiny.en", device="cpu", compute_type="int8")
            self.has_real_model = True
        except ImportError:
            print("Warning: faster-whisper not installed. Using dummy STT.")
            self.has_real_model = False

    def transcribe(self, audio_data: np.ndarray) -> str:
        """
        Converts the raw audio array into transcribed text.
        """
        if self.has_real_model:
            # Whisper expects float audio scaled from -1.0 to 1.0 (float32)
            # Our mic produces int16 (-32768 to 32767)
            audio_float32 = audio_data.astype(np.float32) / 32768.0
            
            # Predict text from the recorded float32 audio
            segments, info = self.model.transcribe(audio_float32, beam_size=5)
            text = " ".join([segment.text for segment in segments])
            return text.strip()
        else:
            return "[Dummy transcribed command]"
