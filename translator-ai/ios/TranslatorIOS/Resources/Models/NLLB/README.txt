NLLB CoreML model should live here.

Current status:
- ONNX export is at translator-ai/onnx/nllb/model.onnx
- CoreML conversion needs a supported converter path (ONNX->CoreML or Torch->CoreML)

Once converted, drop the .mlpackage or .mlmodelc in this folder and the app will load it.
