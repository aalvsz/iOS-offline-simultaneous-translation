import argparse

from onnxruntime.quantization import QuantType, quantize_dynamic


def main() -> None:
    parser = argparse.ArgumentParser(description="Quantize ONNX model")
    parser.add_argument("--in-model", default="onnx/nllb/model.onnx")
    parser.add_argument("--out-model", default="onnx/nllb/model-int8.onnx")
    args = parser.parse_args()

    quantize_dynamic(args.in_model, args.out_model, weight_type=QuantType.QInt8)


if __name__ == "__main__":
    main()
