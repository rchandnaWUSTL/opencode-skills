// Render an HTML file to a PNG with the system WebKit (no browser app, no Dock icon).
// Usage: render in.html out.png width height [scale]
import Cocoa
import WebKit

struct Job { let w: Double; let h: Double; let scale: Double; let out: URL }

let a = CommandLine.arguments
guard a.count >= 5, let w = Double(a[3]), let h = Double(a[4]) else {
  print("usage: render in.html out.png width height [scale]"); exit(2)
}
let job = Job(w: w, h: h, scale: a.count > 5 ? (Double(a[5]) ?? 2) : 2, out: URL(fileURLWithPath: a[2]))
let inURL = URL(fileURLWithPath: a[1]).standardizedFileURL

let app = NSApplication.shared
app.setActivationPolicy(.prohibited)

func save(_ img: NSImage, _ j: Job) {
  let pw = Int(j.w * j.scale), ph = Int(j.h * j.scale)
  guard let rep = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: pw, pixelsHigh: ph, bitsPerSample: 8,
                                    samplesPerPixel: 4, hasAlpha: true, isPlanar: false,
                                    colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0) else { exit(1) }
  rep.size = NSSize(width: j.w, height: j.h)
  NSGraphicsContext.saveGraphicsState()
  NSGraphicsContext.current = NSGraphicsContext(bitmapImageRep: rep)
  NSGraphicsContext.current?.imageInterpolation = .high
  img.draw(in: NSRect(x: 0, y: 0, width: j.w, height: j.h))
  NSGraphicsContext.restoreGraphicsState()
  guard let png = rep.representation(using: .png, properties: [:]) else { exit(1) }
  do { try png.write(to: j.out) } catch { print(error); exit(1) }
  print("wrote \(j.out.path) \(pw)x\(ph)")
  exit(0)
}

final class Loader: NSObject, WKNavigationDelegate {
  let job: Job
  init(_ job: Job) { self.job = job }
  func webView(_ wv: WKWebView, didFinish _: WKNavigation!) {
    let j = job
    DispatchQueue.main.asyncAfter(deadline: .now() + 1.5) {
      let cfg = WKSnapshotConfiguration()
      cfg.rect = CGRect(x: 0, y: 0, width: j.w, height: j.h)
      cfg.snapshotWidth = NSNumber(value: j.w * j.scale)
      wv.takeSnapshot(with: cfg) { img, err in
        guard let img = img else { print("snapshot failed: \(String(describing: err))"); exit(1) }
        save(img, j)
      }
    }
  }
  func webView(_ wv: WKWebView, didFail _: WKNavigation!, withError e: Error) { print(e); exit(1) }
  func webView(_ wv: WKWebView, didFailProvisionalNavigation _: WKNavigation!, withError e: Error) { print(e); exit(1) }
}

let conf = WKWebViewConfiguration()
conf.preferences.setValue(true, forKey: "allowFileAccessFromFileURLs")
let wv = WKWebView(frame: NSRect(x: 0, y: 0, width: w, height: h), configuration: conf)
let win = NSWindow(contentRect: NSRect(x: -20000, y: -20000, width: w, height: h),
                   styleMask: .borderless, backing: .buffered, defer: false)
win.contentView = wv
let loader = Loader(job)
wv.navigationDelegate = loader
wv.loadFileURL(inURL, allowingReadAccessTo: URL(fileURLWithPath: "/"))
DispatchQueue.main.asyncAfter(deadline: .now() + 30) { print("timed out"); exit(1) }
app.run()
