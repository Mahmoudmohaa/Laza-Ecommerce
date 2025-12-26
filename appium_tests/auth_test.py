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
    print("\n--- 🔐 Starting Authentication Test ---")
    
    # الحصول على أبعاد الشاشة
    size = driver.get_window_size()
    w = size['width']
    h = size['height']

    # ====================================================
    # 1. تخطي شاشة الترحيب (Skip)
    # ====================================================
    print("Step 0: Handling Welcome Screen...")
    time.sleep(5) 
    
    # الضغط على زر Skip (أعلى اليمين)
    skip_x = int(w * 0.90)
    skip_y = int(h * 0.06)
    
    print(f"   -> Tapping Skip at: {skip_x}, {skip_y}")
    driver.tap([(skip_x, skip_y)])
    time.sleep(1)
    
    # تأكيد إضافي (احتياطي)
    try:
        wait.until(EC.presence_of_element_located((AppiumBy.XPATH, '//android.widget.EditText[1]')))
    except:
        print("   -> Tapping Skip again...")
        driver.tap([(skip_x, skip_y)])


    # ====================================================
    # 2. تسجيل الدخول (Login)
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
    print("   -> Hiding Keyboard...")
    try:
        driver.hide_keyboard()
    except:
        pass
    
    time.sleep(2)
    
    # --- استراتيجية الضغط على زر Login (المحسنة) ---
    print("   -> Attempting to click Login Button...")

    login_success = False
    
    # المحاولة 1: البحث عن "آخر زر" في القائمة (عادة زر Login هو الأخير في الكود)
    if not login_success:
        try:
            print("      [Attempt 1] Finding last button element...")
            buttons = driver.find_elements(AppiumBy.CLASS_NAME, "android.widget.Button")
            if buttons:
                buttons[-1].click()
                print("      -> Clicked last button found!")
                login_success = True
                time.sleep(2)
        except:
            pass

    # المحاولة 2: الضغط بالإحداثيات (أسفل الشاشة - 92%)
    if not login_success:
        try:
            print("      [Attempt 2] Tapping bottom coordinates (92%)...")
            driver.tap([(int(w * 0.5), int(h * 0.92))])
            time.sleep(2)
        except:
            pass

    # المحاولة 3: الضغط بالإحداثيات (أعلى قليلاً - 85%)
    # للتحقق فقط: هل نجحنا في الدخول؟
    try:
        driver.find_element(AppiumBy.XPATH, '//*[contains(@content-desc, "Laza")]')
    except:
        print("      [Attempt 3] Still at login, tapping slightly higher (85%)...")
        driver.tap([(int(w * 0.5), int(h * 0.85))])
        time.sleep(2)


    # ====================================================
    # 3. التحقق من الوصول للرئيسية
    # ====================================================
    print("Step 2: Verifying Navigation to Home...")
    
    try:
        # ننتظر ظهور أي عنصر يدل على الصفحة الرئيسية
        wait.until(EC.presence_of_element_located((AppiumBy.XPATH, '//*[contains(@content-desc, "Laza") or contains(@text, "Laza") or contains(@content-desc, "Search") or contains(@class, "ImageView")]')))
        print("\n✅✅ TEST PASSED: Successfully logged in and reached Home Screen! ✅✅")
    except Exception as e:
        print("\n❌ Login Failed: Stuck at Login or Welcome screen.")
        # نأخذ سكرين شوت لنرى أين توقف بالضبط
        driver.save_screenshot(os.path.join(current_dir, 'auth_fail_debug.png'))
        raise e

except Exception as e:
    print(f"\n❌❌ TEST FAILED: {e}")
    driver.save_screenshot(os.path.join(current_dir, 'auth_fail.png'))

finally:
    print("Closing App...")
    if 'driver' in locals():
        driver.quit()