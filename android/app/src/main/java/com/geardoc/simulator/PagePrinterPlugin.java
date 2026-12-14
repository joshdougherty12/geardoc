package com.geardoc.simulator;

import android.content.Context;
import android.print.PrintAttributes;
import android.print.PrintManager;
import android.webkit.WebView;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;

/**
 * Prints the page as it stands, under its print styles: Android's WebView has no window.print().
 * The page calls it as {@code PagePrinter.print({ name })} (src/native.ts).
 */
@CapacitorPlugin(name = "PagePrinter")
public class PagePrinterPlugin extends Plugin {

    @PluginMethod
    public void print(PluginCall call) {
        String name = call.getString("name", "GearDoc");
        getActivity().runOnUiThread(() -> {
            WebView webView = getBridge().getWebView();
            PrintManager printer = (PrintManager) getActivity().getSystemService(Context.PRINT_SERVICE);
            if (webView == null || printer == null) {
                call.reject("There is no page to print");
                return;
            }
            // The bolt maps are laid out on US Letter pages (see @page in src/styles.css).
            PrintAttributes letter = new PrintAttributes.Builder().setMediaSize(PrintAttributes.MediaSize.NA_LETTER).build();
            printer.print(name, webView.createPrintDocumentAdapter(name), letter);
            call.resolve();
        });
    }
}
