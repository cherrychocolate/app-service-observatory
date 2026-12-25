import Foundation
import Vision
let request = VNRecognizeTextRequest()
request.recognitionLevel = .accurate
request.recognitionLanguages = ["zh-Hans", "en-US"]
request.usesLanguageCorrection = false
let handler = VNImageRequestHandler(url: URL(fileURLWithPath: CommandLine.arguments[1]), options: [:])
try handler.perform([request])
let rows = (request.results ?? []).compactMap { observation -> [String: Any]? in
 guard let text = observation.topCandidates(1).first else {return nil}
 let b = observation.boundingBox
 return ["text": text.string, "confidence": text.confidence,"x": b.origin.x,"y": b.origin.y,"w":b.width,"h":b.height]
}
let data = try JSONSerialization.data(withJSONObject: rows, options: [.prettyPrinted,.sortedKeys])
FileHandle.standardOutput.write(data)
