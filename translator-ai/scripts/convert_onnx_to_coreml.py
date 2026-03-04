import argparse
import os

import coremltools as ct
import onnx
try:
    from onnx_coreml import convert as onnx_convert
except Exception as exc:
    raise SystemExit(
        "onnx-coreml import failed. It requires older coremltools (nnssa). "
        "Try running this script in a separate env with coremltools<6."
    ) from exc


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert ONNX to CoreML")
    parser.add_argument("--onnx", default="onnx/nllb/model.onnx")
    parser.add_argument("--out", default="coreml/nllb.mlmodel")
    args = parser.parse_args()

    os.makedirs(os.path.dirname(args.out), exist_ok=True)

    mlmodel_path = args.out
    onnx_model = onnx.load(args.onnx)
    mlmodel = onnx_convert(onnx_model)
    mlmodel.save(mlmodel_path)


if __name__ == "__main__":
    main()
