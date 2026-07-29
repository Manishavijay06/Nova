import numpy as np

class CommandRecognizer:
    def __init__(self):
        """
        Initializes the Speech-to-Text engine.
        Using faster-whisper so it runs entirely offline natively.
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

    def listen_and_transcribe(self, mic_stream, duration_seconds=3.0):
        """
        Takes chunks from the microphone continuously for X seconds,
        stitches them together, and runs Speech-to-Text.
        """
        # Calculate exactly how many chunks we need to pull to wait 'duration_seconds'
        chunk_duration = mic_stream.chunk_size / mic_stream.sample_rate
        chunks_needed = int(duration_seconds / chunk_duration)
        
        audio_data = []
        for _ in range(chunks_needed):
            # This read blocks until the next chunk is ready, acting as our "cooldown" timer naturally
            chunk = mic_stream.read()
            audio_data.append(chunk)

        # Combine all audio chunks into one contiguous block
        full_audio = np.concatenate(audio_data, axis=0)
        
        if self.has_real_model:
            # Whisper expects float audio scaled from -1.0 to 1.0 (float32)
            # Our mic produces int16 (-32768 to 32767)
            audio_float32 = full_audio.astype(np.float32) / 32768.0
            
            # Predict text from the recorded 3 seconds of float32 audio
            segments, info = self.model.transcribe(audio_float32, beam_size=5)
            text = " ".join([segment.text for segment in segments])
            return text.strip()
        else:
            return "[Dummy transcribed command]"
