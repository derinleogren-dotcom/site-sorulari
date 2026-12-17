// PDF sayfalarını PNG yapar (göz denetimi için; PyMuPDF gerekmez).
// Kullanım: swift pdf_resim.swift kitap.pdf <çıktı_klasörü> [1,3,12]
import PDFKit; import AppKit
let a = CommandLine.arguments; let doc = PDFDocument(url: URL(fileURLWithPath: a[1]))!
try! FileManager.default.createDirectory(atPath: a[2], withIntermediateDirectories: true); print("sayfa", doc.pageCount)
let secim = a.count > 3 ? a[3].split(separator: ",").map{Int($0)!} : Array(1...doc.pageCount)
for i in secim where i <= doc.pageCount { let p = doc.page(at: i-1)!; let r = p.bounds(for: .mediaBox); let s: CGFloat = 1.6
 let img = NSImage(size: NSSize(width: r.width*s, height: r.height*s)); img.lockFocus(); NSColor.white.set(); NSRect(x:0,y:0,width:r.width*s,height:r.height*s).fill()
 let c = NSGraphicsContext.current!.cgContext; c.scaleBy(x: s, y: s); p.draw(with: .mediaBox, to: c); img.unlockFocus()
 let rep = NSBitmapImageRep(data: img.tiffRepresentation!)!; try! rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: "\(a[2])/s\(i).png")) }
