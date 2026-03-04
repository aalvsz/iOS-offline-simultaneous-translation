import argparse
import os
import sys

ROOT_DIR = os.path.normpath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT_DIR)

from asr.whisper_cpp import transcribe
from translation.nllb_translate import NLLBTranslator
from tts.say_tts import speak


def _default_model_path() -> str:
    return os.path.join(
        os.path.dirname(__file__),
        "..",
        "whisper.cpp",
        "models",
        "ggml-medium.bin",
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Offline es<->en pipeline")
    parser.add_argument("audio", help="Path to WAV/MP3 input")
    parser.add_argument("--src", default="es", help="Source language (es/en)")
    parser.add_argument("--tgt", default="en", help="Target language (es/en)")
    parser.add_argument("--model", default=_default_model_path(), help="Whisper model")
    parser.add_argument("--voice", default=None, help="macOS say voice")
    parser.add_argument("--no-tts", action="store_true", help="Skip TTS")
    args = parser.parse_args()

    transcript = transcribe(args.audio, args.model, args.src)
    print(f"[asr] {transcript}")

    translator = NLLBTranslator()
    translated = translator.translate(transcript, args.src, args.tgt)
    print(f"[translation] {translated}")

    if not args.no_tts:
        speak(translated, args.voice)


if __name__ == "__main__":
    main()
