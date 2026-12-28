# WINTER VILLAGE — Android Icon Pack

Winter-themed Android icon pack based on the supplied visual references. The project generates 42 square 512×512 icon resources, a searchable preview dashboard, and standard Android `appfilter.xml` mappings.

## Build APK

GitHub Actions builds a debug APK on every push to `main` and on manual workflow dispatch. Open **Actions → Build Android APK → latest run → Artifacts** and download `winter-village-debug-apk`.

## OriginOS 7

The APK includes common Android icon-pack metadata and `appfilter.xml`. The dashboard includes an apply guide. Whether OriginOS can import this standard package depends on the theme/import mechanism in the exact firmware; `appfilter.xml` is not a proprietary Vivo theme archive.

## Artwork

`tools/generate_icons.py` creates the 42 winter-styled 512×512 PNG resources and app-filter mapping before compilation. It uses Pillow.

## Local build

Requirements: JDK 17, Android SDK Platform 35, Gradle 8.9.

```bash
python -m pip install Pillow
python tools/generate_icons.py
gradle assembleDebug
```

APK output: `app/build/outputs/apk/debug/app-debug.apk`.
