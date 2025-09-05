from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# --- Logging function ---
def log_result(message):
    with open("test_results.log", "a", encoding="utf-8") as f:
        f.write(message + "\n")
    print(message)

# --- Setup driver function ---
def get_driver():
    driver = webdriver.Chrome()  # Browser will open visibly
    driver.get("https://opensource-demo.orangehrmlive.com/")
    driver.maximize_window()
    return driver

# --- Test 1: Valid Login ---
def test_valid_login():
    driver = get_driver()
    wait = WebDriverWait(driver, 10)

    username = wait.until(EC.presence_of_element_located((By.NAME, "username")))
    password = wait.until(EC.presence_of_element_located((By.NAME, "password")))
    login_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']")))

    username.send_keys("Admin")
    password.send_keys("admin123")
    login_button.click()

    wait.until(EC.url_contains("dashboard"))

    if "dashboard" in driver.current_url.lower():
        log_result("✅ Test 1 Passed: Valid login successful")
    else:
        log_result("❌ Test 1 Failed: Valid login unsuccessful")

    driver.quit()

# --- Test 2: Invalid Login ---
def test_invalid_login():
    driver = get_driver()
    wait = WebDriverWait(driver, 10)

    username = wait.until(EC.presence_of_element_located((By.NAME, "username")))
    password = wait.until(EC.presence_of_element_located((By.NAME, "password")))
    login_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']")))

    username.send_keys("InvalidUser")
    password.send_keys("wrongpass")
    login_button.click()

    error_msg = wait.until(EC.presence_of_element_located((By.XPATH, "//p[contains(@class,'oxd-alert-content-text')]")))

    if "invalid" in error_msg.text.lower():
        log_result("✅ Test 2 Passed: Invalid login rejected")
    else:
        log_result("❌ Test 2 Failed: Invalid login not handled properly")

    driver.quit()

# --- Test 3: Logout ---
def test_logout():
    driver = get_driver()
    wait = WebDriverWait(driver, 10)

    # login first
    username = wait.until(EC.presence_of_element_located((By.NAME, "username")))
    password = wait.until(EC.presence_of_element_located((By.NAME, "password")))
    login_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']")))

    username.send_keys("Admin")
    password.send_keys("admin123")
    login_button.click()

    wait.until(EC.url_contains("dashboard"))

    # open profile menu
    profile_icon = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[@class='oxd-userdropdown-tab']")))
    profile_icon.click()

    logout_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Logout']")))
    logout_button.click()

    wait.until(EC.url_contains("login"))

    if "login" in driver.current_url.lower():
        log_result("✅ Test 3 Passed: Logout successful")
    else:
        log_result("❌ Test 3 Failed: Logout unsuccessful")

    driver.quit()

# --- Run all tests ---
if __name__ == "__main__":
    # clear log file before running
    open("test_results.log", "w").close()

    test_valid_login()
    test_invalid_login()
    test_logout()