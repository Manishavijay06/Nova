from microphone import MicrophoneStream
from wakeword.detector import WakeWordDetector
import time

def main():
    print("WakeWordDetector\n│\n├── model\n├── threshold\n└── detect(audio)")
    print("Loading neural network and storing it in memory...\n")
    
    # Milestone 1: Initialize the detector and load the model
    detector = WakeWordDetector(threshold=0.7)

    # Milestone 2: Initialize the microphone stream
    print("Starting Windows Microphone...")
    mic = MicrophoneStream(sample_rate=16000, chunk_size=1600)
    
    mic.start()
    print("Microphone listening... Data flowing...")

    try:
        # Milestone 3 & 4 & 5: Pipeline & Observability & Decision Making
        while True:
            # 1. Fetch exactly one chunk (e.g., 100 ms of audio -> 1600 samples)
            audio_chunk = mic.read()

            # 2. Detector evaluates the chunk
            is_detected, score = detector.detect(audio_chunk)

            # 3. Observability - Printing precisely what the model thinks.
            # Showing 2 decimal places to see the score progression.
            print(f"{score:.2f}")

            # 4. Control logic decision
            if is_detected:
                print("\nWake word detected!\n")
                
                # In a full app, this is where you'd transition flow:
                # Speech Recognition -> Parser -> Executor
                # For now, we pause shortly to simulate handling the command
                time.sleep(2)
                
                print("Resuming listening...\n")
                # clear out old chunks from the queue
                while not mic.queue.empty():
                    mic.queue.get()
                
    except KeyboardInterrupt:
        print("\nStopping...")
        mic.stop()

if __name__ == "__main__":
    main()
