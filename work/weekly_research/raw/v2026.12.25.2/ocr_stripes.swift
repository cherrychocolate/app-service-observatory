import Foundation
import Vision
import ImageIO
import CoreGraphics
let source = CGImageSourceCreateWithURL(URL(fileURLWithPath: CommandLine.arguments[1]) as CFURL, nil)!
let full = CGImageSourceCreateImageAtIndex(source,0,nil)!
var rows = [[String:Any]]()
for top in stride(from:400,to:full.height-100,by:600) {
 let height = min(750,full.height-top)
 let crop = full.cropping(to:CGRect(x:0,y:top,width:full.width,height:height))!
 let request = VNRecognizeTextRequest()
 request.recognitionLevel = .accurate
 request.recognitionLanguages = ["zh-Hans","en-US"]
 request.usesLanguageCorrection = false
 try VNImageRequestHandler(cgImage:crop,options:[:]).perform([request])
 for observation in request.results ?? [] {
  guard let text=observation.topCandidates(1).first else {continue}
  let b=observation.boundingBox
  rows.append(["text":text.string,"confidence":text.confidence,"x":b.origin.x,"y":1-(Double(top)+(1-b.origin.y)*Double(height))/Double(full.height),"w":b.width,"h":b.height*Double(height)/Double(full.height),"crop_top":top])
 }
}
FileHandle.standardOutput.write(try JSONSerialization.data(withJSONObject:rows,options:[.prettyPrinted,.sortedKeys]))
