import os
import json
import speech_recognition as sr
from pydub import AudioSegment
from pydub.utils import make_chunks

# 🔹 Step 1: Take file input
filename = "C:\\Users\\ASUS\\Downloads\\A one minute TEDx Talk for the digital age _ Woody Roseland _ TEDxMileHigh - (320 Kbps).mp3"

# 🔹 Step 2: Validate file existence
if not os.path.exists(filename):
    print("File does not exist.")
    exit()

# 🔹 Step 3: Validate file extension
if not filename.lower().endswith(".mp3"):
    print("Only MP3 files are allowed.")
    exit()

try:
    # 🔹 Step 4: Load audio using pydub
    audio = AudioSegment.from_mp3(filename)

    # 🔹 Step 5: Detect channels
    channels = audio.channels

    if channels == 1:
        channel_type = "Mono"
    elif channels == 2:
        channel_type = "Stereo"
    else:
        channel_type = f"{channels} Channels"

    print(f"Detected Audio Channel: {channel_type}")

    # 🔹 Step 6: Convert MP3 to WAV (Required for speech recognition)
    wav_file = "temp_audio.wav"
    audio.export(wav_file, format="wav")

    # 🔹 Step 7: Split audio into chunks (30 seconds each)
    chunk_length_ms = 20000  # 30 seconds
    audio_wav = AudioSegment.from_wav(wav_file)
    chunks = make_chunks(audio_wav, chunk_length_ms)

    recognizer = sr.Recognizer()
    full_transcription = ""

    print("Transcribing full audio...")

    for i, chunk in enumerate(chunks):
        chunk_filename = f"chunk_{i}.wav"
        chunk.export(chunk_filename, format="wav")

        with sr.AudioFile(chunk_filename) as source:
            audio_data = recognizer.record(source)

            try:
                text = recognizer.recognize_google(audio_data)
                full_transcription += text + " "
            except sr.UnknownValueError:
                print(f"Chunk {i} could not be understood.")
            except sr.RequestError:
                print("Could not request results from recognition service.")

        os.remove(chunk_filename)

    # 🔹 Step 8: Structure data into dictionary
    transcription_data = {
        "File_Path": os.path.abspath(filename),
        "Channel_Type": channel_type,
        "Full_Transcription": full_transcription.strip()
    }

    # 🔹 Step 9: Convert to JSON
    with open("audio_transcription.json", "w") as json_file:
        json.dump(transcription_data, json_file, indent=4)

    print("Full transcription completed successfully!")
    print("Saved as audio_transcription.json")

    # 🔹 Step 10: Remove temporary WAV file
    if os.path.exists(wav_file):
        os.remove(wav_file)

except Exception as e:
    print("Error processing audio:", e)
