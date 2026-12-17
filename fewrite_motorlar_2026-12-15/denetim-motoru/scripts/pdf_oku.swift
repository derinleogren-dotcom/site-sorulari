// PDF sayfalarını JSON'a döker; denetim.py kullanır. macOS.
//   pdf_oku dosya.pdf                  her sayfa: no, en, boy (mm), dolu (mürekkebin en alt noktası, mm), parca [[yazı, x, y, en, boy], …] (mm, sol üstten)
//   pdf_oku dosya.pdf --levha klasör   12'şer sayfalık küçük resim levhaları (PNG)
//   pdf_oku dosya.pdf --sayfa 9 p.png  tek sayfayı 150 dpi basar
import PDFKit
import ImageIO
import UniformTypeIdentifiers
let a = CommandLine.arguments
func dur(_ m: String) -> Never { FileHandle.standardError.write((m + "\n").data(using: .utf8)!); exit(1) }
guard a.count > 1, let d = PDFDocument(url: URL(fileURLWithPath: a[1])) else { dur("PDF açılamadı") }
let MM = 25.4 / 72.0
func yv(_ x: CGFloat) -> Double { (Double(x) * MM * 100).rounded() / 100 }

func tuval(_ w: Int, _ h: Int) -> CGContext {
  let c = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: w * 4, space: CGColorSpaceCreateDeviceRGB(), bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
  c.setFillColor(CGColor(red: 1, green: 1, blue: 1, alpha: 1)); c.fill(CGRect(x: 0, y: 0, width: w, height: h))
  return c
}
func ciz(_ p: PDFPage, _ c: CGContext, _ x: CGFloat, _ y: CGFloat, _ olcek: CGFloat) {
  c.saveGState(); c.translateBy(x: x, y: y); c.scaleBy(x: olcek, y: olcek); p.draw(with: .mediaBox, to: c); c.restoreGState()
}
func yaz(_ c: CGContext, _ yol: String) {
  guard let g = c.makeImage(), let h = CGImageDestinationCreateWithURL(URL(fileURLWithPath: yol) as CFURL, UTType.png.identifier as CFString, 1, nil) else { dur("yazılamadı: \(yol)") }
  CGImageDestinationAddImage(h, g, nil); CGImageDestinationFinalize(h)
}

if a.count > 3, a[2] == "--levha" {
  try? FileManager.default.createDirectory(atPath: a[3], withIntermediateDirectories: true)
  let w = 372, h = 526, ara = 10, ust = 22
  for s in stride(from: 0, to: d.pageCount, by: 12) {
    let n = min(12, d.pageCount - s), satir = (n + 3) / 4
    let W = 4 * (w + ara) + ara, H = satir * (h + ara + ust) + ara
    let c = tuval(W, H)
    c.setFillColor(CGColor(gray: 0.75, alpha: 1)); c.fill(CGRect(x: 0, y: 0, width: W, height: H))
    for i in 0..<n {
      guard let p = d.page(at: s + i) else { continue }
      let x = ara + (i % 4) * (w + ara), y = H - (i / 4 + 1) * (h + ara + ust)
      c.setFillColor(CGColor(gray: 1, alpha: 1)); c.fill(CGRect(x: x, y: y, width: w, height: h))
      ciz(p, c, CGFloat(x), CGFloat(y), CGFloat(w) / p.bounds(for: .mediaBox).width)
      let t = NSAttributedString(string: "\(s + i + 1)", attributes: [.font: NSFont.boldSystemFont(ofSize: 17)])
      c.textPosition = CGPoint(x: x + 2, y: y + h + 5); CTLineDraw(CTLineCreateWithAttributedString(t), c)
    }
    yaz(c, "\(a[3])/\(String(format: "%03d", s + 1))-\(String(format: "%03d", s + n)).png")
  }
  exit(0)
}
if a.count > 4, a[2] == "--sayfa", let n = Int(a[3]), let p = d.page(at: n - 1) {
  let b = p.bounds(for: .mediaBox), o: CGFloat = 150.0 / 72.0
  let c = tuval(Int(b.width * o), Int(b.height * o)); ciz(p, c, 0, 0, o); yaz(c, a[4]); exit(0)
}

var cikti: [[String: Any]] = []
for i in 0..<d.pageCount {
  guard let p = d.page(at: i) else { continue }
  let b = p.bounds(for: .mediaBox)
  let s = (p.string ?? "") as NSString
  var parca: [[Any]] = []
  var yazi = "", kutu = CGRect.null
  func bitir() {
    let t = yazi.trimmingCharacters(in: .whitespacesAndNewlines)
    if !t.isEmpty && !kutu.isNull { parca.append([t, yv(kutu.minX - b.minX), yv(b.maxY - kutu.maxY), yv(kutu.width), yv(kutu.height)]) }
    yazi = ""; kutu = .null
  }
  var k = 0                                             // PDFKit satır sonlarını metinde sayar, kutularda saymaz
  for j in 0..<s.length {
    let c = s.substring(with: NSRange(location: j, length: 1))
    if c == "\n" || c == "\r" { bitir(); continue }
    let r = p.characterBounds(at: k); k += 1
    if !kutu.isNull && r.width > 0 && c != " " {
      let fark = r.minX - kutu.maxX, ort = max(kutu.height, r.height)
      if abs(r.midY - kutu.midY) > ort * 0.6 || fark > ort * 1.2 || fark < -ort { bitir() }
    }
    yazi += c
    if r.width > 0 && r.height > 0 && c != " " { kutu = kutu.union(r) }
  }
  bitir()
  // Mürekkep: sayfa 2 piksel/mm basılır; 30–278 mm arasındaki satırlardan en alttaki dolu satır ve en uzun boş şerit bulunur.
  let w = Int(Double(b.width) * MM * 2), h = Int(Double(b.height) * MM * 2)
  let c = tuval(w, h); ciz(p, c, 0, 0, CGFloat(w) / b.width)
  let px = c.data!.bindMemory(to: UInt8.self, capacity: w * h * 4)
  var alt = 0, bos = 0, enBos = 0, enBosY = 0
  for y in 60..<min(556, h) {
    var dolu = 0
    for x in 24..<(w - 24) { let q = (y * w + x) * 4; if min(px[q], px[q + 1], px[q + 2]) < 225 { dolu += 1; if dolu > 2 { break } } }
    if dolu > 2 { alt = y; bos = 0 } else { bos += 1; if bos > enBos { enBos = bos; enBosY = y - bos + 1 } }
  }
  cikti.append(["no": i + 1, "en": yv(b.width), "boy": yv(b.height), "dolu": Double(alt) / 2, "bos": Double(enBos) / 2, "bosY": Double(enBosY) / 2, "parca": parca])
}
FileHandle.standardOutput.write(try! JSONSerialization.data(withJSONObject: cikti))
