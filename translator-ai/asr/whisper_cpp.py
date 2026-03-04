import os
import re
import subprocess
from typing import List


def _extract_segments(output: str) -> List[str]:
    segments = []
    for line in output.splitlines():
        line = line.strip()
        if not line:
            continue
        # Whisper.cpp format: [00:00.000 --> 00:01.000] text
        if line.startswith("[") and "]" in line:
            parts = line.split("]", 1)
            text = parts[1].strip()
            if text:
                segments.append(text)
        elif re.match(r"^[A-Za-z].*", line):
            segments.append(line)
    return segments


def transcribe(audio_path: str, model_path: str, language: str) -> str:
    if not os.path.exists(audio_path):
        raise FileNotFoundError(f"Audio not found: {audio_path}")
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model not found: {model_path}")

    base_dir = os.path.normpath(os.path.join(os.path.dirname(model_path), ".."))
    whisper_main = os.path.join(base_dir, "bin", "main")
    if not os.path.exists(whisper_main):
        whisper_main = os.path.join(base_dir, "main")
    if not os.path.exists(whisper_main):
        raise FileNotFoundError(
            "whisper.cpp main binary not found. Build whisper.cpp first."
        )

    cmd = [
        whisper_main,
        "-m",
        model_path,
        "-f",
        audio_path,
        "--language",
        language,
    ]
    result = subprocess.run(cmd, check=True, capture_output=True, text=True)
    segments = _extract_segments(result.stdout)
    return " ".join(segments).strip()
