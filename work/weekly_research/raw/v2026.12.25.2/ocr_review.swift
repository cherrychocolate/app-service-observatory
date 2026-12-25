import Foundation
import Vision
import ImageIO
import CoreGraphics
let full=CGImageSourceCreateImageAtIndex(CGImageSourceCreateWithURL(URL(fileURLWithPath:CommandLine.arguments[1]) as CFURL,nil)!,0,nil)!
let rois=try JSONSerialization.jsonObject(with:Data(contentsOf:URL(fileURLWithPath:CommandLine.arguments[2]))) as! [[String:Int]]
var results=[[String:Any]]()
for roi in rois {
 let crop=full.cropping(to:CGRect(x:100,y:roi["top"]!,width:1700,height:70))!
 let context=CGContext(data:nil,width:crop.width*3,height:crop.height*3,bitsPerComponent:8,bytesPerRow:0,space:CGColorSpaceCreateDeviceRGB(),bitmapInfo:CGImageAlphaInfo.premultipliedLast.rawValue)!
 context.interpolationQuality = .high
 context.draw(crop,in:CGRect(x:0,y:0,width:crop.width*3,height:crop.height*3))
 let request=VNRecognizeTextRequest();request.recognitionLevel = .accurate;request.recognitionLanguages=["zh-Hans","en-US"];request.usesLanguageCorrection=false
 try VNImageRequestHandler(cgImage:context.makeImage()!,options:[:]).perform([request])
 results.append(["rank":roi["rank"]!,"cells":(request.results ?? []).map { ["text":$0.topCandidates(1).first!.string,"x":$0.boundingBox.origin.x] }])
}
FileHandle.standardOutput.write(try JSONSerialization.data(withJSONObject:results,options:[.prettyPrinted]))
