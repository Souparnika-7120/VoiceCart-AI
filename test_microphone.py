import sounddevice as sd
import numpy as np

DEVICE_ID=1
SAMPLE_RATE=16000
DURATION=5
print("VoiceCart microphone test")
print("-------------------------")

device=sd.query_devices(DEVICE_ID)
print("Selected device:")
print(device)
print("\nStarting recording...")
print("Speak now!")

try:
    recording=sd.rec(
        int(DURATION*SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="float32",
        device=DEVICE_ID
    )
    sd.wait()
    print("\nRecording completed successfully!")

    print("Recording shape:",recording.shape)
    print("Maximum amplitude:",np.max(np.abs(recording)))
    print("Average amplitude:",np.mean(np.abs(recording)))
except Exception as e:
    print("\nMICROPHONE ERROR")
    print("------------------")
    print("Error type:",type(e).__name__)
    print("Error:",e)