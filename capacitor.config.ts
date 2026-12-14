import type { CapacitorConfig } from '@capacitor/cli';

/**
 * The iOS and Android apps: the same build as the web (dist/), models and all, inside a native WebView,
 * so the apps work offline. `npm run app:sync` rebuilds it and copies it into ios/ and android/.
 * The appId is a placeholder until it is registered with Apple and Google; change it here and in
 * both native projects before that.
 */
const config: CapacitorConfig = {
  appId: 'com.geardoc.simulator',
  appName: 'GearDoc',
  webDir: 'dist',
  // The title bar's spruce green, shown while the page loads.
  backgroundColor: '#1b3b2b',
  ios: {
    // The page is one screen and scrolls inside its panel; the WebView itself should not bounce.
    scrollEnabled: false,
  },
  plugins: {
    SystemBars: {
      // index.html asks for viewport-fit=cover; saying so up front avoids a jump as the page loads.
      initialViewportFitValueHint: 'cover',
    },
  },
};

export default config;
