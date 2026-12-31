
import whisper
import os
import json

# Folders
AUDIO_FOLDER = "audio"
HINDI_FOLDER = "transcripts/hindi"
ENGLISH_FOLDER = "transcripts/english"

os.makedirs(HINDI_FOLDER, exist_ok=True)
os.makedirs(ENGLISH_FOLDER, exist_ok=True)

# Load model once
print("Loading Whisper model...")
model = whisper.load_model("small")

# Process all MP3 files
for filename in os.listdir(AUDIO_FOLDER):

    if not filename.lower().endswith(".mp3"):
        continue

    audio_path = os.path.join(AUDIO_FOLDER, filename)
    video_name = os.path.splitext(filename)[0]

    print(f"\nProcessing: {filename}")

    try:
        # 1. Hindi transcription
        hindi_result = model.transcribe(
            audio_path,
            language="hi",
            task="transcribe",
            fp16=False
        )

        # 2. English translation
        english_result = model.transcribe(
            audio_path,
            language="hi",
            task="translate",
            fp16=False
        )

        # Save Hindi transcript
        with open(
            os.path.join(HINDI_FOLDER, video_name + ".json"),
            "w",
            encoding="utf-8"
        ) as f:
            json.dump(hindi_result, f, ensure_ascii=False, indent=4)

        with open(
            os.path.join(HINDI_FOLDER, video_name + ".txt"),
            "w",
            encoding="utf-8"
        ) as f:
            f.write(hindi_result["text"])

        # Save English transcript
        with open(
            os.path.join(ENGLISH_FOLDER, video_name + ".json"),
            "w",
            encoding="utf-8"
        ) as f:
            json.dump(english_result, f, ensure_ascii=False, indent=4)

        with open(
            os.path.join(ENGLISH_FOLDER, video_name + ".txt"),
            "w",
            encoding="utf-8"
        ) as f:
            f.write(english_result["text"])

        print(f"Completed: {video_name}")

    except Exception as e:
        print(f"Error processing {filename}: {e}")

print("\nAll transcription tasks finished!")
