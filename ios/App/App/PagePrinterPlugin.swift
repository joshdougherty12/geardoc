import UIKit
import Capacitor

/// Prints the page as it stands, under its print styles: a WKWebView has no window.print().
/// The page calls it as `PagePrinter.print({ name })` (src/native.ts).
@objc(PagePrinterPlugin)
public class PagePrinterPlugin: CAPPlugin, CAPBridgedPlugin {
    public let identifier = "PagePrinterPlugin"
    public let jsName = "PagePrinter"
    public let pluginMethods: [CAPPluginMethod] = [
        CAPPluginMethod(name: "print", returnType: CAPPluginReturnPromise)
    ]

    @objc func print(_ call: CAPPluginCall) {
        DispatchQueue.main.async {
            guard let webView = self.bridge?.webView else {
                call.reject("There is no page to print")
                return
            }
            let info = UIPrintInfo(dictionary: nil)
            info.outputType = .general
            info.jobName = call.getString("name") ?? "GearDoc"
            let printer = UIPrintInteractionController.shared
            printer.printInfo = info
            printer.printFormatter = webView.viewPrintFormatter()
            let done: UIPrintInteractionController.CompletionHandler = { _, completed, error in
                if let error = error {
                    call.reject(error.localizedDescription)
                } else {
                    call.resolve(["printed": completed])
                }
            }
            // An iPad shows the print options as a popover, which needs somewhere to point.
            if UIDevice.current.userInterfaceIdiom == .pad {
                let middle = CGRect(x: webView.bounds.midX, y: webView.bounds.midY, width: 1, height: 1)
                printer.present(from: middle, in: webView, animated: true, completionHandler: done)
            } else {
                printer.present(animated: true, completionHandler: done)
            }
        }
    }
}

/// The app's bridge, with the app's own plugins registered on it.
class GearDocViewController: CAPBridgeViewController {
    override open func capacitorDidLoad() {
        bridge?.registerPluginInstance(PagePrinterPlugin())
    }
}
