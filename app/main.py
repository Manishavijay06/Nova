from microphone import MicrophoneStream
from wakeword.detector import WakeWordDetector
from speech.recorder import CommandRecorder
from speech.transcriber import SpeechTranscriber
from parser.intent import parse_command

def main():
    print("WakeWordDetector\n│\n├── model\n├── threshold\n└── detect(audio)")
    print("Loading neural network and storing it in memory...\n")
    
    detector = WakeWordDetector(threshold=0.7)

    recorder = CommandRecorder()
    transcriber = SpeechTranscriber()

    print("Starting Windows Microphone...")
    mic = MicrophoneStream(sample_rate=16000, chunk_size=1600)
    
    mic.start()
    print("Microphone listening... Data flowing...")

    try:
        while True:
            audio_chunk = mic.read()

            is_detected, score = detector.detect(audio_chunk)

            print(f"{score:.2f}")

            if is_detected:
                print("\nWake word detected!\n")
                
                print("Listening for command for 3 seconds (cooldown period)...")
                
                audio = recorder.record(mic, duration_seconds=3.0)
                command_text = transcriber.transcribe(audio)
                
                print(f"\n=> Whisper Output: {command_text}")
                
                parsed_command = parse_command(command_text)
                print(f"=> Parsed Intent: {parsed_command}\n")
                
                print("Resuming listening...\n")
                
                detector.reset()
                
                while not mic.queue.empty():
                    mic.queue.get()
                
    except KeyboardInterrupt:
        print("\nStopping...")
        mic.stop()

if __name__ == "__main__":
    main()
