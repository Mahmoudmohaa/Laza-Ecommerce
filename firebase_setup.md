# Firebase Setup Guide

This guide will walk you through setting up Firebase for the Laza e-commerce app.

## Prerequisites

- Firebase account (create at [firebase.google.com](https://firebase.google.com))
- Flutter project initialized
- Android Studio / Xcode (for platform-specific setup)

## Step 1: Create Firebase Project

1. Go to [Firebase Console](https://console.firebase.google.com/)
2. Click "Add project" or select existing project: **laza-app-fc168**
3. Follow the setup wizard:
   - Enter project name: `laza-app-fc168`
   - Enable/disable Google Analytics (optional)
   - Click "Create project"

## Step 2: Add Android App

1. In Firebase Console, click "Add app" → Android
2. Enter package name: `com.example.laza`
   - Check `android/app/build.gradle.kts` for `applicationId`
3. Register app
4. Download `google-services.json`
5. Place the file at: `android/app/google-services.json`
   - **Note**: This file should already exist in your project

## Step 3: Add iOS App

1. In Firebase Console, click "Add app" → iOS
2. Enter Bundle ID: `com.example.laza`
   - Check `ios/Runner/Info.plist` for `CFBundleIdentifier`
3. Register app
4. Download `GoogleService-Info.plist`
5. Place the file at: `ios/Runner/GoogleService-Info.plist`
   - **Important**: Replace the template file with your actual file

## Step 4: Enable Authentication

1. In Firebase Console, go to **Authentication** → **Sign-in method**
2. Enable **Email/Password**:
   - Click on "Email/Password"
   - Toggle "Enable"
   - Click "Save"

## Step 5: Create Firestore Database

1. In Firebase Console, go to **Firestore Database**
2. Click "Create database"
3. Choose **Start in test mode** (for development)
   - **Important**: For production, use the rules in `firestore.rules`
4. Select a location (choose closest to your users)
5. Click "Enable"

## Step 6: Deploy Firestore Rules

### Option A: Using Firebase CLI

1. Install Firebase CLI:
   ```bash
   npm install -g firebase-tools
   ```

2. Login to Firebase:
   ```bash
   firebase login
   ```

3. Initialize Firebase (if not done):
   ```bash
   firebase init firestore
   ```
   - Select existing project: `laza-app-fc168`
   - Use existing `firestore.rules` file

4. Deploy rules:
   ```bash
   firebase deploy --only firestore:rules
   ```

### Option B: Using Firebase Console

1. Go to **Firestore Database** → **Rules** tab
2. Copy the contents of `firestore.rules`
3. Paste into the rules editor
4. Click "Publish"

## Step 7: Install Flutter Dependencies

The following packages are already in `pubspec.yaml`:
- `firebase_core: ^4.3.0`
- `firebase_auth: ^6.1.3`
- `cloud_firestore: ^6.1.1`

Install them:
```bash
flutter pub get
```

## Step 8: iOS Additional Setup

1. Install CocoaPods dependencies:
   ```bash
   cd ios
   pod install
   cd ..
   ```

2. Open Xcode workspace (not project):
   ```bash
   open ios/Runner.xcworkspace
   ```

3. In Xcode, ensure `GoogleService-Info.plist` is added to the target:
   - Check "Runner" target → "Build Phases" → "Copy Bundle Resources"
   - If missing, drag and drop the file

## Step 9: Verify Setup

### Android
1. Run the app:
   ```bash
   flutter run
   ```
2. Try signing up with a test email
3. Check Firebase Console → Authentication → Users (should see new user)
4. Check Firestore → Data (should see `users/{uid}` document)

### iOS
1. Run on simulator or device:
   ```bash
   flutter run
   ```
2. Verify same as Android

## Troubleshooting

### Android Issues

**Error: "Default FirebaseApp is not initialized"**
- Ensure `google-services.json` is in `android/app/`
- Run `flutter clean` and `flutter pub get`
- Rebuild: `flutter build apk`

**Error: "Plugin not found"**
- Run `flutter pub get`
- Check `android/build.gradle.kts` includes Google services classpath

### iOS Issues

**Error: "GoogleService-Info.plist not found"**
- Verify file is at `ios/Runner/GoogleService-Info.plist`
- Check Xcode project includes it in "Copy Bundle Resources"

**Error: "Pod install failed"**
- Run `cd ios && pod deintegrate && pod install`
- Check CocoaPods version: `pod --version`

### Firestore Issues

**Error: "Permission denied"**
- Check Firestore rules are deployed
- Verify rules allow authenticated users
- Check user is logged in

**Error: "Collection not found"**
- Collections are created automatically on first write
- Ensure you're writing to correct path: `users/{uid}`, `carts/{uid}/items/{productId}`, etc.

## Security Rules Summary

The `firestore.rules` file enforces:
- Users can only read/write their own `users/{uid}` document
- Users can only access their own `carts/{userId}/items/{productId}`
- Users can only access their own `favorites/{userId}/items/{productId}`

## Next Steps

- Test authentication flow
- Test cart functionality
- Test favorites functionality
- Review Firestore data structure
- Consider production security rules

## Support

For issues:
1. Check Firebase Console for errors
2. Review Flutter logs: `flutter run -v`
3. Check Firestore rules syntax
4. Verify all configuration files are in place

