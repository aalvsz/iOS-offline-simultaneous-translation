import SwiftUI

struct ContentView: View {
    @State private var inputText = ""
    @State private var outputText = ""
    @State private var isRunning = false
    @StateObject private var modelStatus = CoreMLStatus()

    var body: some View {
        NavigationStack {
            VStack(spacing: 16) {
                Text("Offline SimulTranslate")
                    .font(.system(size: 28, weight: .bold, design: .rounded))

                VStack(alignment: .leading, spacing: 6) {
                    Text("Model Status")
                        .font(.caption)
                        .foregroundColor(.secondary)
                    HStack {
                        statusPill(title: "Whisper", ok: modelStatus.whisperLoaded)
                        statusPill(title: "NLLB", ok: modelStatus.nllbLoaded)
                    }
                    if let error = modelStatus.whisperError, !modelStatus.whisperLoaded {
                        Text("Whisper: \(error)")
                            .font(.footnote)
                            .foregroundColor(.secondary)
                    }
                    if let error = modelStatus.nllbError, !modelStatus.nllbLoaded {
                        Text("NLLB: \(error)")
                            .font(.footnote)
                            .foregroundColor(.secondary)
                    }
                }

                VStack(alignment: .leading, spacing: 8) {
                    Text("Input (ES/EN)")
                        .font(.caption)
                        .foregroundColor(.secondary)
                    TextEditor(text: $inputText)
                        .frame(minHeight: 120)
                        .padding(8)
                        .background(Color(.secondarySystemBackground))
                        .clipShape(RoundedRectangle(cornerRadius: 12))
                }

                VStack(alignment: .leading, spacing: 8) {
                    Text("Output")
                        .font(.caption)
                        .foregroundColor(.secondary)
                    TextEditor(text: $outputText)
                        .frame(minHeight: 120)
                        .padding(8)
                        .background(Color(.secondarySystemBackground))
                        .clipShape(RoundedRectangle(cornerRadius: 12))
                }

                HStack(spacing: 12) {
                    Button(action: toggleRunning) {
                        Text(isRunning ? "Stop" : "Start")
                            .frame(maxWidth: .infinity)
                    }
                    .buttonStyle(.borderedProminent)

                    Button(action: clearAll) {
                        Text("Clear")
                            .frame(maxWidth: .infinity)
                    }
                    .buttonStyle(.bordered)
                }

                Text("Backend: Python pipeline ready locally")
                    .font(.footnote)
                    .foregroundColor(.secondary)
            }
            .padding()
            .navigationTitle("Translator")
            .onAppear {
                modelStatus.loadModels()
            }
        }
    }

    private func toggleRunning() {
        isRunning.toggle()
    }

    private func clearAll() {
        inputText = ""
        outputText = ""
    }

    private func statusPill(title: String, ok: Bool) -> some View {
        Text(title)
            .font(.caption)
            .padding(.horizontal, 10)
            .padding(.vertical, 6)
            .background(ok ? Color.green.opacity(0.2) : Color.orange.opacity(0.2))
            .foregroundColor(ok ? .green : .orange)
            .clipShape(Capsule())
    }
}

#Preview {
    ContentView()
}
