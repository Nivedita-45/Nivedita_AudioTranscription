import os
import json
import time
from mutagen.mp3 import MP3

filename = "C:\\Users\\ASUS\\Downloads\\417819265-44100-2-39fa2513aa275.mp3"

# 🔹 Validate file existence
if not os.path.exists(filename):
    print("File does not exist.")
    exit()

# 🔹 Validate file extension
if not filename.lower().endswith(".mp3"):
    print("Only MP3 files are allowed.")
    exit()

try:
    # 🔹 Extract OS-level metadata
    file_stats = os.stat(filename)

    file_size = file_stats.st_size
    creation_time = time.ctime(file_stats.st_ctime)
    modification_time = time.ctime(file_stats.st_mtime)

    # 🔹 Extract technical audio metadata
    audio = MP3(filename)

    duration = audio.info.length
    bitrate = audio.info.bitrate
    sample_rate = audio.info.sample_rate
    channels = audio.info.channels

    # Determine mono/stereo
    channel_type = "Mono" if channels == 1 else "Stereo" if channels == 2 else f"{channels} Channels"

    codec = audio.mime[0] if audio.mime else "Unknown"

    metadata = {
        "File_Path": os.path.abspath(filename),
        "File_Size_Bytes": file_size,
        "Creation_Date_OS": creation_time,
        "Modification_Date_OS": modification_time,
        "Duration_Seconds": duration,
        "Bitrate_bps": bitrate,
        "Sample_Rate_Hz": sample_rate,
        "Channels": channel_type,
        "Audio_Codec": codec
    }

    # 🔹 Save to JSON
    with open("audio_technical_metadata.json", "w") as json_file:
        json.dump(metadata, json_file, indent=4)

    print("Technical audio metadata extracted successfully!")
    print("Saved as audio_technical_metadata.json")

except Exception as e:
    print("Error processing MP3:", e)
