
import os
import subprocess

input_folder = "videos"
output_folder = "audio"

os.makedirs(output_folder, exist_ok=True)

for filename in os.listdir(input_folder):
    if filename.lower().endswith(".mp4"):

        input_path = os.path.join(input_folder, filename)

        output_name = os.path.splitext(filename)[0] + ".mp3"
        output_path = os.path.join(output_folder, output_name)

        command = [
            "ffmpeg",
            "-i", input_path,
            "-vn",
            "-c:a", "libmp3lame",
            "-b:a", "128k",
            "-y",
            output_path
        ]

        print(f"Converting: {filename}")

        subprocess.run(command, check=True)

print("All videos converted successfully!")
