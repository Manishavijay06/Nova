import sounddevice as sd

SAMPLE_RATE = 16000

def callback(indata, frames, time, status):
    if status:
        print(status)

    print(f"Received {frames} frames")

print("Listening... Press Ctrl+C to stop.")

with sd.InputStream(
    samplerate=SAMPLE_RATE,
    channels=1,
    dtype="int16",
    callback=callback,
):
    while True:
        pass