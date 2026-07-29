import sounddevice as sd
import numpy as np
import queue

class MicrophoneStream:
    def __init__(self, sample_rate=16000, chunk_size=1600):
        self.sample_rate = sample_rate
        self.chunk_size = chunk_size
        self.queue = queue.Queue()
        self.stream = sd.InputStream(
            samplerate=self.sample_rate,
            channels=1,
            dtype='int16',
            blocksize=self.chunk_size,
            callback=self._callback
        )

    def _callback(self, indata, frames, time, status):
        # We ignore status here, or we can print it if there's an error
        # Copy the numpy array and put it in the queue
        self.queue.put(indata.copy().flatten())

    def start(self):
        self.stream.start()

    def stop(self):
        self.stream.stop()
        self.stream.close()

    def read(self):
        """Returns the next audio chunk from the queue (blocking)."""
        return self.queue.get()
