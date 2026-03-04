# Translator AI (offline es<->en)

This folder is a Python-first prototype for offline simultaneous translation. It wires together:
- Whisper.cpp for ASR
- NLLB (distilled) for translation
- macOS `say` or Piper for TTS

## Setup

### 1) Python environment

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2) Whisper.cpp

```bash
git clone https://github.com/ggerganov/whisper.cpp
cd whisper.cpp
make -j
./models/download-ggml-model.sh medium
```

### 3) Quick test (ASR only)

```bash
./whisper.cpp/bin/main -m whisper.cpp/models/ggml-medium.bin -f audio_samples/test_es.wav --language es
```

### 4) Full pipeline

```bash
python scripts/pipeline.py audio_samples/test_es.wav --src es --tgt en
```

## Notes

- This repo expects `whisper.cpp` to live at `translator-ai/whisper.cpp`.
- The NLLB model is large. If `models/nllb` exists it will be used locally; otherwise it will download on first run.
- If you want ONNX export/quantization, use `scripts/export_onnx.py` and `scripts/quantize_onnx.py`.

## CoreML conversion

### Whisper (ASR encoder)

```bash
PATH=translator-ai/.venv-coreml/bin:$PATH \
  ./whisper.cpp/models/generate-coreml-model.sh base
```

This generates `translator-ai/whisper.cpp/models/ggml-base-encoder.mlmodelc`.

### NLLB (translation)

ONNX export works:

```bash
translator-ai/.venv-coreml/bin/python scripts/export_onnx.py \
  --model models/nllb --out onnx/nllb --opset 17
```

CoreML conversion is blocked with current toolchains because `onnx-coreml` requires
older `coremltools` (the nnssa backend). If you want to try anyway, run
`scripts/convert_onnx_to_coreml.py` in a separate env with `coremltools<6`.

## iOS integration (next phase)

- Convert to CoreML or keep Python backend for prototyping.
- See `ios/README.md` for the next steps when you want the Xcode scaffold.
