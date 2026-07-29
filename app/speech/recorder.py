import numpy as np
from typing import Any

class CommandRecorder:
    def __init__(self):
        """
        Initializes the CommandRecorder.
        Responsibility: Record audio chunks from the microphone into a continuous NumPy array.
        """
        pass

    def record(self, mic_stream: Any, duration_seconds: float = 3.0) -> np.ndarray:
        """
        Reads audio chunks from the microphone for the specified duration.
        Returns a single continuous NumPy array of the raw audio.
        """
        # Calculate exactly how many chunks we need to pull to wait 'duration_seconds'
        chunk_duration = mic_stream.chunk_size / mic_stream.sample_rate
        chunks_needed = int(duration_seconds / chunk_duration)
        
        audio_data = []
        for _ in range(chunks_needed):
            # This read blocks until the next chunk is ready
            chunk = mic_stream.read()
            audio_data.append(chunk)

        # Combine all audio chunks into one contiguous block
        full_audio = np.concatenate(audio_data, axis=0)
        return full_audio
