import argparse
import subprocess
import sys


def main() -> None:
    parser = argparse.ArgumentParser(description="Export NLLB to ONNX")
    parser.add_argument("--model", default="facebook/nllb-200-distilled-600M")
    parser.add_argument("--out", default="onnx/nllb")
    parser.add_argument("--opset", type=int, default=17)
    args = parser.parse_args()

    cmd = [
        sys.executable,
        "-m",
        "transformers.onnx",
        "--model",
        args.model,
        "--opset",
        str(args.opset),
        args.out,
    ]
    subprocess.run(cmd, check=True)


if __name__ == "__main__":
    main()
