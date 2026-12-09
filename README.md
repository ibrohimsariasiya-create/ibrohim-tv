# IBROHIM TV — Android build

This repository wraps the supplied IBROHIM TV HTML app with Capacitor for Android phones,
Android TV devices and Android TV boxes.

## Build an APK with GitHub Actions

1. Upload the contents of this ZIP to the root of the `ibrohim-tv` repository.
2. Commit the files to the `main` branch.
3. Open the repository's **Actions** tab.
4. Select **Build IBROHIM TV APK** and open the latest run.
5. When the run succeeds, download the `ibrohim-tv-debug-apk` artifact.
6. Extract the artifact ZIP; it contains the installable debug APK.

The workflow also starts automatically after a push to `main`.

## Important limitations

- This creates a **debug APK** for installation/testing, not a signed release APK/AAB for Google Play.
- The original HTML is included unchanged. Its IPTV playback still depends on stream format,
  provider availability, CORS/network restrictions, codecs and Android device compatibility.
- The HTML references external CDN resources; those resources need internet access.
- HTTP IPTV streams are permitted in this initial test build. This is less secure than HTTPS.
- Android TV remote navigation and phone touch interaction must still be tested on real devices.
