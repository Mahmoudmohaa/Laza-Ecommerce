# APK Builds Directory

This directory should contain the built APK files for Android.

## Building APK

To build a debug APK:
```bash
flutter build apk --debug
```

To build a release APK:
```bash
flutter build apk --release
```

The APK will be located at:
`build/app/outputs/flutter-apk/app-debug.apk` (debug)
`build/app/outputs/flutter-apk/app-release.apk` (release)

## For Appium Tests

The Appium tests expect the debug APK at:
`build/app/outputs/flutter-apk/app-debug.apk`

