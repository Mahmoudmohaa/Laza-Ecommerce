# iOS Build Instructions

## Prerequisites

1. **macOS**: iOS builds require macOS and Xcode
2. **Xcode**: Install from Mac App Store (latest version recommended)
3. **CocoaPods**: Install if not already installed
   ```bash
   sudo gem install cocoapods
   ```

## Firebase Setup for iOS

1. **Add iOS App to Firebase**:
   - Go to [Firebase Console](https://console.firebase.google.com/)
   - Select project: `laza-app-fc168`
   - Click "Add app" → iOS
   - Enter Bundle ID: `com.example.laza`
   - Download `GoogleService-Info.plist`

2. **Place GoogleService-Info.plist**:
   - Copy the downloaded file to: `ios/Runner/GoogleService-Info.plist`
   - Replace the template file

3. **Install Pods**:
   ```bash
   cd ios
   pod install
   cd ..
   ```

## Building for iOS

### Debug Build (Simulator)
```bash
flutter build ios --debug
```

### Release Build (Device)
```bash
flutter build ios --release
```

### Run on Simulator
```bash
flutter run
```

### Run on Physical Device
1. Connect iPhone via USB
2. Trust the computer on iPhone
3. Open Xcode: `open ios/Runner.xcworkspace`
4. Select your device in Xcode
5. Click Run

## Troubleshooting

- **Pod install issues**: Run `cd ios && pod deintegrate && pod install`
- **Signing errors**: Configure signing in Xcode
- **Firebase errors**: Verify `GoogleService-Info.plist` is correctly placed

