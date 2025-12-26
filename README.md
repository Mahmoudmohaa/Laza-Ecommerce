# Laza – E-commerce Mobile App 🛍️

A complete university-graded Flutter mobile application for e-commerce, featuring Firebase authentication, Cloud Firestore integration, and automated testing with Appium.

## 📱 Project Overview

Laza is a fully functional e-commerce mobile application built with Flutter, demonstrating modern mobile app development practices including:
- User authentication with Firebase
- Real-time data synchronization with Cloud Firestore
- Product catalog integration with Platzi Fake Store API
- Automated end-to-end testing with Appium

## ✨ Features

### Authentication
- ✅ Email/password signup
- ✅ Email/password login
- ✅ Password reset
- ✅ Auto-login (persist auth state)
- ✅ Firestore user document creation: `users/{uid}` → email, createdAt

### Onboarding & Entry
- ✅ Optional simple onboarding screen
- ✅ Unauthenticated → Login/Signup
- ✅ Authenticated → Home

### Home & Product Catalog
- ✅ Fetch products using Platzi Fake Store API:
  - `GET /products`
  - `GET /products/{id}`
- ✅ Display product image, title, price
- ✅ Local search filter
- ✅ Smooth scrolling

### Product Details
- ✅ Product image, title, price, description
- ✅ Add to cart
- ✅ Add to favorites

### Cart & Checkout (Firestore)
- ✅ Firestore structure: `carts/{userId}/items/{productId}`
- ✅ Add item
- ✅ Remove item
- ✅ Update quantity
- ✅ Cart screen with items list and subtotal
- ✅ Mock checkout → Success screen
- ✅ Clear cart after checkout

### Favorites (Firestore)
- ✅ Firestore structure: `favorites/{userId}/items/{productId}`
- ✅ Add/remove favorites
- ✅ Favorites screen
- ✅ Empty state when no favorites

### Profile & Settings
- ✅ Display user email
- ✅ Logout

### Error Handling & UI States
- ✅ Loading indicators
- ✅ Alert dialogs
- ✅ Empty states (empty cart, empty favorites)

## 🛠️ Technology Stack

- **Frontend**: Flutter (Dart)
- **Backend**:
  - Firebase Authentication (Email/Password only)
  - Cloud Firestore (cart + favorites only)
- **API**: Platzi Fake Store API
- **Testing**: Appium (2 end-to-end tests)

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

- **Flutter SDK** (3.x or higher)
  - Download from [flutter.dev](https://flutter.dev/docs/get-started/install)
  - Verify: `flutter doctor`
- **Android Studio** (for Android SDK & Emulator)
- **Firebase Account** (for backend services)
- **Node.js** (for Appium)
- **Python 3.x** (for Appium test scripts)

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd laza
```

### 2. Install Flutter Dependencies

```bash
flutter pub get
```

### 3. Firebase Setup

**Important**: Complete Firebase setup before running the app.

See detailed instructions in [`firebase_setup.md`](firebase_setup.md)

Quick steps:
1. Create/select Firebase project: `laza-app-fc168`
2. Add Android app (package: `com.example.laza`)
3. Download `google-services.json` → place in `android/app/`
4. Add iOS app (bundle: `com.example.laza`)
5. Download `GoogleService-Info.plist` → place in `ios/Runner/`
6. Enable Email/Password authentication
7. Create Firestore database
8. Deploy Firestore rules (see `firestore.rules`)

### 4. Firestore Rules Installation

Deploy security rules:

**Option A: Firebase CLI**
```bash
npm install -g firebase-tools
firebase login
firebase init firestore
firebase deploy --only firestore:rules
```

**Option B: Firebase Console**
1. Go to Firestore Database → Rules
2. Copy contents of `firestore.rules`
3. Paste and publish

## 📱 Running the App

### Android

1. **Start Android Emulator** (or connect physical device)
2. **Run the app**:
   ```bash
   flutter run
   ```
3. **Build APK** (for testing):
   ```bash
   flutter build apk --debug
   ```

### iOS

**Note**: iOS builds require macOS and Xcode.

1. **Install CocoaPods dependencies**:
   ```bash
   cd ios
   pod install
   cd ..
   ```

2. **Open in Xcode**:
   ```bash
   open ios/Runner.xcworkspace
   ```

3. **Run the app**:
   ```bash
   flutter run
   ```

See [`builds/ios_instructions/README.md`](builds/ios_instructions/README.md) for detailed iOS setup.

## 🧪 Running Appium Tests

This project includes exactly **2 end-to-end tests** using Appium.

### Prerequisites

1. **Install Appium Server**:
   ```bash
   npm install -g appium
   ```

2. **Install UiAutomator2 Driver**:
   ```bash
   appium driver install uiautomator2
   ```

3. **Install Python Client**:
   ```bash
   pip install Appium-Python-Client
   ```

4. **Build Debug APK**:
   ```bash
   flutter build apk --debug
   ```

### Test Credentials

Dedicated test accounts (create in Firebase before running):

- **Auth Test**: `appium.test@laza.com` / `Test123456!`
- **Cart Test**: `appium.cart@laza.com` / `Test123456!`

### Running Tests

1. **Start Appium Server** (Terminal 1):
   ```bash
   appium
   ```

2. **Run Tests** (Terminal 2):
   ```bash
   # Test 1: Authentication Flow
   python appium_tests/auth_test.py

   # Test 2: Cart Functionality
   python appium_tests/cart_test.py
   ```

### Test Documentation

- **Test Cases**: See [`appium_tests/test_cases.md`](appium_tests/test_cases.md)
- **Test Summary**: See [`appium_tests/test_summary.md`](appium_tests/test_summary.md)

## 📂 Repository Structure

```
laza/
├── lib/
│   ├── models/              # Data models (Product)
│   ├── screens/             # UI Screens
│   │   ├── onboarding_screen.dart
│   │   ├── login_screen.dart
│   │   ├── signup_screen.dart
│   │   ├── home_screen.dart
│   │   ├── product_details_screen.dart
│   │   ├── cart_screen.dart
│   │   ├── favorites_screen.dart
│   │   ├── profile_screen.dart
│   │   └── order_success_screen.dart
│   ├── services/            # Firebase & API services
│   │   ├── api_service.dart
│   │   ├── cart_services.dart
│   │   ├── favorites_service.dart
│   │   └── user_service.dart
│   └── main.dart            # App entry point
├── appium_tests/            # Appium test scripts
│   ├── auth_test.py         # Authentication test
│   ├── cart_test.py         # Cart functionality test
│   ├── test_cases.md        # Test documentation
│   └── test_summary.md      # Test results summary
├── assets/                  # Images and static files
├── docs/
│   ├── screenshots/         # App screenshots (add manually)
│   └── results/             # Test results (add manually)
├── builds/
│   ├── apk/                 # APK builds (add manually)
│   └── ios_instructions/     # iOS build instructions
├── video/                   # Demo video (add manually)
├── test/                    # Unit/widget tests
├── android/                 # Android configuration
├── ios/                     # iOS configuration
├── firebase.json            # Firebase CLI configuration
├── firestore.rules          # Firestore security rules
├── firebase_setup.md        # Firebase setup guide
└── README.md                # This file
```

## 📸 Screenshots

Screenshots should be added to [`docs/screenshots/`](docs/screenshots/) directory.

Required screenshots:
- Login/Signup screens
- Home screen with products
- Product details
- Cart screen
- Favorites screen
- Profile screen
- Order success screen

## 🎥 Demo Video

A 1-3 minute demo video should be placed in [`video/`](video/) directory.

The video should showcase:
- Signup/Login
- Browse products
- Product details
- Favorites
- Cart
- Mock checkout
- Logout

See [`video/README.md`](video/README.md) for recording instructions.

## 🔒 Security

### Firestore Rules

The app uses security rules defined in `firestore.rules`:
- Users can only read/write their own `users/{uid}` document
- Users can only access their own `carts/{userId}/items/{productId}`
- Users can only access their own `favorites/{userId}/items/{productId}`

**Important**: Deploy these rules before production use.

## 🐛 Troubleshooting

### Firebase Issues

- **"Default FirebaseApp is not initialized"**
  - Verify `google-services.json` is in `android/app/`
  - Verify `GoogleService-Info.plist` is in `ios/Runner/`
  - Run `flutter clean` and rebuild

### Appium Issues

- **"Cannot connect to Appium server"**
  - Ensure Appium is running: `appium`
  - Check port 4723 is available

- **"APK not found"**
  - Build APK: `flutter build apk --debug`

### Build Issues

- **Android**: Run `flutter clean && flutter pub get`
- **iOS**: Run `cd ios && pod install && cd ..`

## 📚 Documentation

- **Firebase Setup**: [`firebase_setup.md`](firebase_setup.md)
- **Test Cases**: [`appium_tests/test_cases.md`](appium_tests/test_cases.md)
- **Test Summary**: [`appium_tests/test_summary.md`](appium_tests/test_summary.md)
- **iOS Instructions**: [`builds/ios_instructions/README.md`](builds/ios_instructions/README.md)
- **Video Instructions**: [`video/README.md`](video/README.md)

## 🎓 Project Requirements Compliance

This project strictly follows the official specification:

✅ **Tech Stack**: Flutter, Firebase Auth, Cloud Firestore, Platzi API, Appium  
✅ **Authentication**: Email/password signup, login, password reset, auto-login  
✅ **User Documents**: Firestore `users/{uid}` with email, createdAt  
✅ **Onboarding**: Optional simple onboarding screen  
✅ **Product Catalog**: Platzi API integration, search filter  
✅ **Cart**: Firestore `carts/{userId}/items/{productId}`, quantity management  
✅ **Favorites**: Firestore `favorites/{userId}/items/{productId}`  
✅ **Testing**: Exactly 2 Appium end-to-end tests  
✅ **Documentation**: Complete README, test cases, setup guides  
✅ **Repository Structure**: All required directories and files  

## 📝 License

This project is created for educational purposes as a university final exam project.

## 👨‍💻 Author

University Student - Final Exam Project

---

**Note**: This is a complete implementation following all specified requirements. Ensure Firebase is properly configured before running the app.
