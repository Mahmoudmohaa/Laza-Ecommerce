# Appium Test Cases Documentation

This document describes the two end-to-end test cases for the Laza e-commerce app.

## Test Environment

- **Testing Framework**: Appium
- **Language**: Python 3.x
- **Platform**: Android
- **Driver**: UiAutomator2
- **Appium Server**: http://127.0.0.1:4723

## Test Credentials

Dedicated test accounts are used for automated testing:

### Test Account 1 (Auth Test)
- **Email**: `appium.test@laza.com`
- **Password**: `Test123456!`

### Test Account 2 (Cart Test)
- **Email**: `appium.cart@laza.com`
- **Password**: `Test123456!`

**Note**: These accounts should be created in Firebase Authentication before running tests.

---

## Test Case 1: Authentication Flow

### Description
This test verifies the complete authentication flow: signup, login, and navigation to home screen.

### Preconditions
1. Appium server is running on `http://127.0.0.1:4723`
2. Android emulator is running and connected
3. APK is built and located at: `build/app/outputs/flutter-apk/app-debug.apk`
4. Test account does NOT exist in Firebase (for signup test)

### Test Steps

1. **Launch App**
   - Appium connects to device
   - App is installed and launched
   - Onboarding screen appears (or login screen if skipped)

2. **Navigate to Signup** (if on login screen)
   - Tap "Sign Up" link
   - Verify signup screen is displayed

3. **Sign Up**
   - Enter email: `appium.test@laza.com`
   - Enter password: `Test123456!`
   - Enter confirm password: `Test123456!`
   - Tap "Sign Up" button
   - Wait for navigation

4. **Verify Home Screen**
   - Wait for home screen to load
   - Verify presence of "Laza Products" title or search bar
   - Verify products are displayed

5. **Logout** (optional cleanup)
   - Navigate to profile screen
   - Tap logout button
   - Verify return to login screen

### Expected Results
- ✅ App launches successfully
- ✅ Signup screen is accessible
- ✅ User account is created in Firebase
- ✅ Navigation to home screen occurs after signup
- ✅ Home screen displays products
- ✅ User document is created in Firestore: `users/{uid}`

### How to Run

```bash
# Terminal 1: Start Appium server
appium

# Terminal 2: Run the test
cd laza
python appium_tests/auth_test.py
```

### Tools & Versions
- **Appium**: 2.x
- **Python**: 3.8+
- **Appium-Python-Client**: Latest
- **UiAutomator2 Driver**: Latest
- **Flutter**: 3.x
- **Android SDK**: API 28+

---

## Test Case 2: Cart Functionality

### Description
This test verifies the complete cart flow: adding products to cart, viewing cart, and verifying items.

### Preconditions
1. Appium server is running on `http://127.0.0.1:4723`
2. Android emulator is running and connected
3. APK is built and located at: `build/app/outputs/flutter-apk/app-debug.apk`
4. Test account exists OR test will login first

### Test Steps

1. **Launch App**
   - Appium connects to device
   - App is installed and launched

2. **Login** (if not already logged in)
   - Enter email: `appium.cart@laza.com`
   - Enter password: `Test123456!`
   - Tap "Login" button
   - Wait for home screen

3. **Navigate to Product**
   - Wait for home screen to load
   - Wait for products to load (5 seconds)
   - Tap on first product in grid
   - Wait for product details screen

4. **Add to Cart**
   - Scroll to "Add to Cart" button (if needed)
   - Tap "Add to Cart" button
   - Verify success message (optional)

5. **Navigate to Cart**
   - Go back to home screen
   - Tap cart icon in app bar
   - Wait for cart screen to load

6. **Verify Item in Cart**
   - Verify cart screen displays items
   - Verify "Checkout" button is present
   - Verify item details are visible

### Expected Results
- ✅ App launches successfully
- ✅ Login works (if needed)
- ✅ Product details screen opens
- ✅ "Add to Cart" button is accessible
- ✅ Product is added to cart in Firestore: `carts/{userId}/items/{productId}`
- ✅ Cart screen displays the added item
- ✅ Cart total is calculated correctly
- ✅ "Checkout" button is visible

### How to Run

```bash
# Terminal 1: Start Appium server
appium

# Terminal 2: Run the test
cd laza
python appium_tests/cart_test.py
```

### Tools & Versions
- **Appium**: 2.x
- **Python**: 3.8+
- **Appium-Python-Client**: Latest
- **UiAutomator2 Driver**: Latest
- **Flutter**: 3.x
- **Android SDK**: API 28+

---

## Test Execution Notes

### Screenshots
- Failed tests automatically save screenshots to `appium_tests/` directory
- Screenshot naming: `{test_name}_fail.png`

### Logs
- Test execution logs are printed to console
- Appium server logs show detailed interaction

### Troubleshooting

**Issue**: "Cannot connect to Appium server"
- **Solution**: Ensure Appium is running: `appium`
- Check port 4723 is not blocked

**Issue**: "APK not found"
- **Solution**: Build APK first: `flutter build apk --debug`

**Issue**: "Element not found"
- **Solution**: 
  - Increase wait time
  - Check element selectors match current UI
  - Verify app is fully loaded

**Issue**: "Test account already exists"
- **Solution**: 
  - Delete test account from Firebase Console
  - Or use different test credentials

### Test Maintenance

- Update selectors if UI changes
- Adjust wait times based on app performance
- Update test credentials if needed
- Review screenshots for failed tests

---

## Test Summary

See `test_summary.md` for execution results and analysis.

