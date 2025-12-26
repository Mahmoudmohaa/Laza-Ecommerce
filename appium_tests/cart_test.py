import os
import time
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# --- إعداد المسارات ---
current_dir = os.path.dirname(os.path.abspath(__file__))
app_path = os.path.join(current_dir, '..', 'build', 'app', 'outputs', 'flutter-apk', 'app-debug.apk')

# --- إعدادات المحاكي ---
options = UiAutomator2Options()
options.platform_name = 'Android'
options.automation_name = 'UiAutomator2'
options.device_name = 'Android Emulator'
options.app = app_path
options.no_reset = False 

# --- بدء الاتصال ---
print("Connecting to Appium Server...")
driver = webdriver.Remote('http://127.0.0.1:4723', options=options)
wait = WebDriverWait(driver, 20)

try:
    print("\n--- 🛒 Starting Full Cart Scenario ---")
    
    # الحصول على أبعاد الشاشة
    size = driver.get_window_size()
    w = size['width']
    h = size['height']

    # ====================================================
    # 1. تخطي شاشة الترحيب (Skip)
    # ====================================================
    print("Step 0: Handling Welcome Screen...")
    time.sleep(4)
    
    # الضغط على زر Skip (أعلى اليمين)
    skip_x = int(w * 0.90)
    skip_y = int(h * 0.06)
    
    print(f"   -> Tapping Skip at: {skip_x}, {skip_y}")
    driver.tap([(skip_x, skip_y)])
    time.sleep(1)
    
    # تأكيد إضافي (أحياناً اللمسة الأولى لا تستجيب)
    try:
        # لو لم يظهر حقل الايميل، نضغط مرة أخرى
        if not driver.find_elements(AppiumBy.XPATH, '//android.widget.EditText[1]'):
            print("   -> Tapping Skip again...")
            driver.tap([(skip_x, skip_y)])
    except:
        driver.tap([(skip_x, skip_y)])


    # ====================================================
    # 2. تسجيل الدخول (Login) - (تم التعديل لإصلاح المشكلة) 🛠️
    # ====================================================
    print("Step 1: Logging in...")
    
    # إدخال الإيميل
    email_field = wait.until(EC.presence_of_element_located((AppiumBy.XPATH, '//android.widget.EditText[1]')))
    email_field.click()
    email_field.send_keys("test@test.com")
    
    # إدخال الباسورد
    print("   -> Entering Password...")
    pass_field = driver.find_element(AppiumBy.XPATH, '//android.widget.EditText[2]')
    pass_field.click()
    pass_field.send_keys("123456")
    
    # إخفاء الكيبورد
    try: driver.hide_keyboard()
    except: pass
    time.sleep(1)

    print("   -> Attempting to Click Login Button...")

    # الطريقة 1: البحث عن آخر زر في الشاشة (Class Name)
    # في صفحة الدخول، زر Login هو الزر الوحيد أو الأخير عادةً
    clicked = False
    try:
        buttons = driver.find_elements(AppiumBy.CLASS_NAME, "android.widget.Button")
        if buttons:
            print("   -> Found buttons, clicking the last one...")
            buttons[-1].click()
            clicked = True
    except Exception as e:
        print(f"   -> Button click failed: {e}")

    # الطريقة 2: إذا لم تنجح الأولى، نضغط بالإحداثيات (أسفل الشاشة)
    if not clicked:
        print("   -> Clicking via Coordinates (Bottom Center)...")
        # نضغط عند 94% من الارتفاع (أسفل جداً)
        driver.tap([(int(w * 0.5), int(h * 0.94))])
    
    # انتظار بسيط للانتقال
    time.sleep(3)


    # ====================================================
    # 3. اختيار المنتج
    # ====================================================
    print("Step 2: Waiting for Home & Selecting Product...")
    
    # التحقق من الوصول للرئيسية
    try:
        wait.until(EC.presence_of_element_located((AppiumBy.XPATH, '//*[contains(@content-desc, "Laza") or contains(@text, "Laza") or contains(@content-desc, "Search")]')))
    except:
        # محاولة أخيرة للضغط على زر Login لو كنا ما زلنا في صفحة الدخول
        print("   ⚠️ Still at Login? Trying Coordinate Click again...")
        driver.tap([(int(w * 0.5), int(h * 0.92))]) # نجرب ارتفاع مختلف قليلاً
        wait.until(EC.presence_of_element_located((AppiumBy.XPATH, '//*[contains(@content-desc, "Laza")]')))

    time.sleep(3)

    # الضغط على المنتج الأول
    prod_x = int(w * 0.25)
    prod_y = int(h * 0.35)
    print(f"   -> Tapping Product at: {prod_x}, {prod_y}")
    driver.tap([(prod_x, prod_y)])

    print("   -> Waiting for Product Details...")
    wait.until(EC.presence_of_element_located((AppiumBy.XPATH, '//*[contains(@content-desc, "Description") or contains(@text, "Description") or contains(@text, "Price") or contains(@class, "Button")]')))


    # ====================================================
    # 4. الإضافة للسلة
    # ====================================================
    print("Step 3: Scrolling to 'Add to Cart'...")
    time.sleep(1)
    
    try:
        add_btn = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 
            'new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView(new UiSelector().textContains("Cart"))')
        add_btn.click()
        print("   -> 'Add to Cart' clicked via Scroll!")
    except:
        print("   -> Scroll search failed, tapping bottom button location...")
        driver.tap([(int(w * 0.5), int(h * 0.92))])

    time.sleep(2)


    # ====================================================
    # 5. فتح السلة والدفع
    # ====================================================
    print("Step 4: Going Back and Opening Cart...")
    driver.back()
    time.sleep(2)

    # الضغط على أيقونة السلة (أعلى اليمين)
    cart_icon_x = int(w * 0.82)
    cart_icon_y = int(h * 0.07)
    
    print(f"   -> Tapping Cart Icon at: {cart_icon_x}, {cart_icon_y}")
    driver.tap([(cart_icon_x, cart_icon_y)])
    
    time.sleep(3)

    print("Step 5: Clicking Checkout...")
    try:
        checkout_btn = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 
            'new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView(new UiSelector().textContains("Checkout"))')
        checkout_btn.click()
        print("   -> Checkout Button Clicked!")
    except:
        driver.find_element(AppiumBy.XPATH, '//android.widget.Button[@content-desc="Checkout" or @text="Checkout"]').click()

    print("\n✅✅ TEST PASSED: Full Cycle Completed Successfully! ✅✅")

except Exception as e:
    print(f"\n❌❌ TEST FAILED: {e}")
    driver.save_screenshot(os.path.join(current_dir, 'cart_full_fail.png'))

finally:
    print("Closing App...")
    if 'driver' in locals():
        driver.quit()