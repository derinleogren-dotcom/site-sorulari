// PDF'de sözcüğün geçtiği sayfaları (ya da verilen sayfaları) düz metin yazar. macOS.
// Kullanım: swift pdf_sayfa.swift kitap.pdf "çözünme"   |   swift pdf_sayfa.swift kitap.pdf 149-152
import PDFKit
let a = CommandLine.arguments
guard a.count > 2, let d = PDFDocument(url: URL(fileURLWithPath: a[1])) else { print("Kullanım: swift pdf_sayfa.swift kitap.pdf \"sözcük\" | 149-152"); exit(1) }
let s = a[2].split(separator: "-").compactMap { Int($0) }
let sayfalar: [Int] = s.isEmpty
  ? (0..<d.pageCount).filter { (d.page(at: $0)?.string ?? "").range(of: a[2], options: .caseInsensitive, locale: Locale(identifier: "tr")) != nil }
  : Array(max(0, s[0] - 1)..<min(d.pageCount, (s.last ?? s[0])))
if s.isEmpty { print("\(sayfalar.count) sayfa: " + sayfalar.map { String($0 + 1) }.joined(separator: ", ")) }
for i in sayfalar.prefix(8) { print("\n--- PDF sayfası \(i + 1)\n" + (d.page(at: i)?.string ?? "")) }
