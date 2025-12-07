import uuid
import subprocess
import json
import os
from pydub import AudioSegment

def detect_silence_ffmpeg(input_file):
    print("🔍 Running FFmpeg silence detection (fast)...")

    cmd = [
        "ffmpeg",
        "-i", input_file,
        "-af", "silencedetect=noise=-30dB:d=1",
        "-f", "null", "-"
    ]

    result = subprocess.run(cmd, stderr=subprocess.PIPE, text=True)
    output = result.stderr

    silence_starts = []
    silence_ends = []

    for line in output.split("\n"):
        if "silence_start" in line:
            silence_starts.append(float(line.split("silence_start: ")[-1]))
        if "silence_end" in line:
            silence_ends.append(float(line.split("silence_end: ")[-1].split(" ")[0]))

    return silence_starts, silence_ends


def split_using_ffmpeg(input_file):
    # Prepare output folder
    output_dir = "output_songs"
    os.makedirs(output_dir, exist_ok=True)

    # Detect silence
    silence_starts, silence_ends = detect_silence_ffmpeg(input_file)

    if not silence_starts:
        print("❌ No silence detected. Try adjusting noise/duration values.")
        return

    print("📌 Silence segments detected:", len(silence_starts))

    # Load audio only once
    audio = AudioSegment.from_mp3(input_file)
    audio_len = len(audio) / 1000

    # Build cut timestamps
    cut_points = [0] + silence_ends + [audio_len]

    for i in range(len(cut_points) - 1):
        start = cut_points[i] * 1000
        end = cut_points[i + 1] * 1000

        chunk = audio[start:end]
        unique_name = str(uuid.uuid4())[:8]
        output_path = os.path.join(output_dir, f"song_{i+1}_{unique_name}.mp3")

        chunk.export(output_path, format="mp3")
        print(f"✅ Saved: {output_path}")

    print("\n✨ Done! Songs extracted quickly using FFmpeg.")


if __name__ == "__main__":
    input_file = input("Enter path to MP3 file: ").strip()
    split_using_ffmpeg(input_file)
