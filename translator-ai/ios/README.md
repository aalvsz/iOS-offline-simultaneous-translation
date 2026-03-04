# iOS integration notes

The Xcode project scaffold lives at `TranslatorIOS/TranslatorIOS.xcodeproj`.
You can open it directly or use SweetPad to Build & Run.

You have two main paths:

## Option A: CoreML

1. Export NLLB to ONNX and convert to CoreML.
2. Convert Whisper to CoreML or use a smaller Apple-friendly ASR model.
3. Use `AVAudioEngine` for streaming audio.
4. Use `MLModel` for inference.

### Current CoreML artifacts

- Whisper encoder CoreML (base): `TranslatorIOS/Resources/Models/Whisper/ggml-base-encoder.mlmodelc`
- NLLB ONNX export: `../onnx/nllb/model.onnx` (CoreML conversion pending)

CoreML conversions were done in a separate env: `translator-ai/.venv-coreml`.

## Option B: Python backend (prototype)

1. Run the Python pipeline locally.
2. Create a Swift UI and call Python via sockets or HTTP.
3. Keep the interface minimal and focus on latency.

When you are ready, I can generate the Xcode project scaffold.
