import CoreML
import Foundation

final class CoreMLStatus: ObservableObject {
    @Published var whisperLoaded = false
    @Published var nllbLoaded = false
    @Published var whisperError: String?
    @Published var nllbError: String?

    func loadModels() {
        loadWhisperEncoder()
        loadNLLB()
    }

    private func loadWhisperEncoder() {
        guard let url = Bundle.main.url(
            forResource: "ggml-base-encoder",
            withExtension: "mlmodelc",
            subdirectory: "Models/Whisper"
        ) else {
            whisperLoaded = false
            whisperError = "Whisper CoreML encoder not found"
            return
        }

        do {
            _ = try MLModel(contentsOf: url)
            whisperLoaded = true
            whisperError = nil
        } catch {
            whisperLoaded = false
            whisperError = error.localizedDescription
        }
    }

    private func loadNLLB() {
        let candidates: [(String, String, String?)] = [
            ("nllb", "mlmodelc", "Models/NLLB"),
            ("nllb", "mlpackage", "Models/NLLB"),
        ]

        for (name, ext, subdir) in candidates {
            if let url = Bundle.main.url(forResource: name, withExtension: ext, subdirectory: subdir) {
                do {
                    _ = try MLModel(contentsOf: url)
                    nllbLoaded = true
                    nllbError = nil
                    return
                } catch {
                    nllbLoaded = false
                    nllbError = error.localizedDescription
                    return
                }
            }
        }

        nllbLoaded = false
        nllbError = "NLLB CoreML model not found"
    }
}
