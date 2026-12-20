// Vault's listener for macOS 26 and later: Japanese speech -> text with Apple's own on-device
// recogniser (Speech framework). Nothing leaves the Mac.
//
//   apple-listen --check            {"status": "installed" | "supported" | "downloading" | "unsupported"}
//   apple-listen --install          downloads Apple's speech model for the language (about 400 MB)
//   apple-listen AUDIO.wav          one JSON line per stretch of speech, with every word's time:
//                                   {"s": 1.2, "e": 4.5, "w": [[1.2, 1.5, "word", 0.93], ...]}
// `--lang ja-JP` picks the language. Built by make_listen.sh.
import AVFoundation
import Foundation
import Speech

func out(_ x: [String: Any]) {
    guard let d = try? JSONSerialization.data(withJSONObject: x, options: [.sortedKeys]) else { return }
    FileHandle.standardOutput.write(d + Data("\n".utf8))
}
func r2(_ x: Double) -> Double { x.isFinite ? (x * 1000).rounded() / 1000 : 0 }

@main struct Main {
    static func main() async {
        var args = Array(CommandLine.arguments.dropFirst())
        var lang = "ja-JP"
        if let i = args.firstIndex(of: "--lang"), i + 1 < args.count {
            lang = args[i + 1]
            args.removeSubrange(i...(i + 1))
        }
        do {
            guard SpeechTranscriber.isAvailable,
                  let loc = await SpeechTranscriber.supportedLocale(equivalentTo: Locale(identifier: lang)) else {
                out(["status": "unsupported"])
                exit(args.first == "--check" ? 0 : 3)
            }
            let tr = SpeechTranscriber(locale: loc, transcriptionOptions: [], reportingOptions: [],
                                       attributeOptions: [.audioTimeRange, .transcriptionConfidence])
            let status = await AssetInventory.status(forModules: [tr])
            if args.first == "--check" {
                let s = status == .installed ? "installed" : status == .downloading ? "downloading"
                    : status == .supported ? "supported" : "unsupported"
                out(["status": s])
                return
            }
            if args.first == "--install" || status != .installed {
                if let req = try await AssetInventory.assetInstallationRequest(supporting: [tr]) {
                    out(["installing": true])
                    try await req.downloadAndInstall()
                }
                if args.first == "--install" {
                    out(["status": "installed"])
                    return
                }
            }
            guard let path = args.first else { exit(2) }
            let file = try AVAudioFile(forReading: URL(fileURLWithPath: path))
            let an = SpeechAnalyzer(modules: [tr])
            let reader = Task {
                for try await x in tr.results {
                    var w: [[Any]] = []
                    for run in x.text.runs {
                        let t = String(x.text[run.range].characters)
                        guard let r = run.audioTimeRange else {          // punctuation without a time
                            if var last = w.popLast() { last[2] = (last[2] as! String) + t; w.append(last) }
                            continue
                        }
                        w.append([r2(r.start.seconds), r2(r.end.seconds), t, r2(run.transcriptionConfidence ?? 1)])
                    }
                    out(["s": r2(x.range.start.seconds), "e": r2(x.range.end.seconds), "w": w])
                }
            }
            if let end = try await an.analyzeSequence(from: file) {
                try await an.finalizeAndFinish(through: end)
            } else {
                await an.cancelAndFinishNow()
            }
            try await reader.value
        } catch {
            out(["error": error.localizedDescription])
            exit(1)
        }
    }
}
