import { Capacitor, registerPlugin, SystemBars, SystemBarsStyle, SystemBarType } from '@capacitor/core';

/** Running as the iOS or Android app (Capacitor) rather than in a browser. */
export const inApp = Capacitor.isNativePlatform();

/** The app's own plugin: prints the page as it stands, under its print styles (a WebView has no window.print). */
const PagePrinter = registerPlugin<{ print(options: { name: string }): Promise<void> }>('PagePrinter');

/** Prints the page; `name` names the print job. */
export function printPage(name: string): void {
  if (!inApp) {
    window.print();
    return;
  }
  PagePrinter.print({ name }).catch((error: unknown) => console.warn('print failed', error));
}

export interface TextFile {
  name: string;
  type: string;
  text: string;
}

/** Saves text files: downloads in a browser, the share sheet (Save to Files, Drive, mail) in the app. */
export async function saveFiles(files: TextFile[]): Promise<void> {
  if (!inApp) {
    for (const file of files) download(file);
    return;
  }
  const [{ Directory, Encoding, Filesystem }, { Share }] = await Promise.all([import('@capacitor/filesystem'), import('@capacitor/share')]);
  const uris: string[] = [];
  for (const file of files) {
    const { uri } = await Filesystem.writeFile({ path: file.name, data: file.text, directory: Directory.Cache, encoding: Encoding.UTF8 });
    uris.push(uri);
  }
  // Closing the sheet without choosing anything rejects; that is not an error.
  await Share.share({ files: uris, dialogTitle: files.length === 1 ? files[0]?.name : undefined }).catch(() => {});
}

function download({ name, type, text }: TextFile): void {
  const url = URL.createObjectURL(new Blob([text], { type }));
  const link = document.createElement('a');
  link.href = url;
  link.download = name;
  link.click();
  window.setTimeout(() => URL.revokeObjectURL(url), 10_000);
}

/**
 * App-only start-up: light status bar text over the green title bar, and Android's back button closing
 * an open sheet before it leaves the app (a WebView does not pass it to the page the way Chrome does).
 */
export async function startApp(): Promise<void> {
  if (!inApp) return;
  SystemBars.setStyle({ style: SystemBarsStyle.Dark, bar: SystemBarType.StatusBar }).catch(() => {});
  if (Capacitor.getPlatform() !== 'android') return;
  const { App } = await import('@capacitor/app');
  await App.addListener('backButton', ({ canGoBack }) => {
    const sheet = document.querySelector<HTMLDialogElement>('dialog[open]');
    if (sheet) sheet.close();
    else if (canGoBack) window.history.back();
    else void App.minimizeApp();
  });
}
