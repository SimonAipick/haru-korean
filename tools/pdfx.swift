import PDFKit
import AppKit
// pdfx text <pdf> -> prints "=== p<i>" + first 160 chars per page
// pdfx extract <pdf> <out.pdf> <i,j,k...> (0-based)
// pdfx render <pdf> <i> <out.png> <widthPx>
let a = CommandLine.arguments
guard let doc = PDFDocument(url: URL(fileURLWithPath: a[2])) else { print("open fail"); exit(1) }
switch a[1] {
case "text":
  for i in 0..<doc.pageCount {
    let s = (doc.page(at: i)?.string ?? "").replacingOccurrences(of: "\n", with: " ")
    print("=== p\(i): " + String(s.prefix(Int(a.count > 3 ? a[3] : "160") ?? 160)))
  }
case "extract":
  let out = PDFDocument()
  let idx = a[4].split(separator: ",").map { Int($0)! }
  for (n, i) in idx.enumerated() { out.insert(doc.page(at: i)!.copy() as! PDFPage, at: n) }
  out.write(to: URL(fileURLWithPath: a[3]))
  print("pages \(out.pageCount)")
case "render":
  let p = doc.page(at: Int(a[3])!)!
  let box = p.bounds(for: .mediaBox)
  let w = CGFloat(Double(a[5])!); let h = w * box.height / box.width
  let img = p.thumbnail(of: NSSize(width: w, height: h), for: .mediaBox)
  let rep = NSBitmapImageRep(data: img.tiffRepresentation!)!
  try! rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: a[4]))
case "merge":
  // pdfx merge <first.pdf> <out.pdf> <second.pdf> ... (first is a[2])
  let out = PDFDocument()
  var n = 0
  for path in [a[2]] + Array(a[4...]) {
    let d = PDFDocument(url: URL(fileURLWithPath: path))!
    for i in 0..<d.pageCount { out.insert(d.page(at: i)!.copy() as! PDFPage, at: n); n += 1 }
  }
  out.write(to: URL(fileURLWithPath: a[3]))
  print("pages \(n)")
default: print("?")
}
