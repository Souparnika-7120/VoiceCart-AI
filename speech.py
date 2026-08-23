import sounddevice as sd
import numpy as np
from faster_whisper import WhisperModel
from backend.nlp import parse_command
import requests

#SETTINGS
DEVICE_ID=1
SAMPLE_RATE=16000
DURATION=5
MODEL_SIZE="tiny"

#LOAD WHISPER MODEL
print("Loading Whisper model....")
model=WhisperModel(
    MODEL_SIZE,
    device="cpu",
    compute_type="int8"
)
print("Whisper model loaded successfully!")

#RECORD AUIDO
def record_audio():
    """
    Record audio from the computer microphone.
    """
    print("\nSpeak your shopping command...")
    print(f"Recording for {DURATION} seconds...")
    recording=sd.rec(
        int(DURATION*SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="float32",
        device=DEVICE_ID
    )
    sd.wait()
    print("Recording completed!")
    audio= recording.flatten()
    #Remove DC offset
    audio=audio-np.mean(audio)
    return audio


#SPEECH TO TEXT
def speech_to_text(audio):
    """
    Convert recorded audio into text using Faster-Whisper.
    """
    print("Converting speech to text...")
    segments,info=model.transcribe(
        audio,
        language="en",
        beam_size=5,
        vad_filter=True,
        vad_parameters=dict(
            min_silence_duration_ms=500
        )
    )
    text=""
    for segment in segments:
        text +=segment.text+ " "
    return text.strip()
#Add an API Function
def send_command_to_api(command):
    url="http://127.0.0.1:8000/command"
    try:
        response=requests.post(
            url,
            json={"text":command}
        )
        if response.status_code==200:
            return response.json()
        print("API Error:",response.status_code)
        print(response.text)
    except requests.exceptions.ConnectionError:
        print("Could not connect to VoiceCart API.")
        print("Make sure FastAPI is running.")
    return None


#MAIN TEST
if __name__=="__main__":
    print("\n===========================")
    print("   VoiceCart AI")
    print(" Speech Recognition Test")
    print("=============================")

    audio=record_audio()
    print("\nAudio statistics:")
    print("Maximum amplitude:",np.max(np.abs(audio)))
    print("Average amplitude:",np.mean(np.abs(audio)))
    text=speech_to_text(audio)
    print("\nRecognized command:")
    print("---------------------")
    print(text)

    if text:
        print("\nParsing command...")
        result=parse_command(text)
        print("\nParsed command:")
        print(result)
        print("\nSending command to VoiceCart API...")
        api_result=send_command_to_api(text)
        if api_result:
            print("\nVoiceCart Response:")
            print("---------------------")
            print(api_result)
    else:
        print("No speech detected.")
    print("\nSpeech test completed.")
