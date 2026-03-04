import subprocess
from typing import Optional


def speak(text: str, voice: Optional[str] = None) -> None:
    if voice:
        cmd = ["say", "-v", voice, text]
    else:
        cmd = ["say", text]
    subprocess.run(cmd, check=True)
