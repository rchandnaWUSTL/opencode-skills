// Combine PNGs into one PDF, one page per image, each page sized to its image (2x renders -> 72 dpi points = pixels / 2).
// Usage: to_pdf out.pdf a.png b.png ...
import Cocoa

let a = CommandLine.arguments
guard a.count >= 3 else { print("usage: to_pdf out.pdf a.png [b.png ...]"); exit(2) }
let out = URL(fileURLWithPath: a[1]) as CFURL
guard let ctx = CGContext(out, mediaBox: nil, nil) else { print("cannot create PDF"); exit(1) }
for path in a.dropFirst(2) {
  guard let src = CGImageSourceCreateWithURL(URL(fileURLWithPath: path) as CFURL, nil),
        let img = CGImageSourceCreateImageAtIndex(src, 0, nil) else { print("cannot read \(path)"); exit(1) }
  var box = CGRect(x: 0, y: 0, width: Double(img.width) / 2, height: Double(img.height) / 2)
  ctx.beginPage(mediaBox: &box)
  ctx.interpolationQuality = .high
  ctx.draw(img, in: box)
  ctx.endPage()
}
ctx.closePDF()
print("wrote \(a[1]) (\(a.count - 2) pages)")
