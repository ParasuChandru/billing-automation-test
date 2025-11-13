from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Setup: Initialize the browser (Chrome in this example)
driver = webdriver.Chrome()

try:
    # Step 1: Log in to BillingCenter (assumes you have a login page)
    driver.get("https://your-billingcenter-url/login")
    driver.find_element(By.ID, "username").send_keys("test_user")
    driver.find_element(By.ID, "password").send_keys("your_password")
    driver.find_element(By.ID, "loginBtn").click()
    time.sleep(2)  # Wait for dashboard to load

    # Step 2: Navigate to Policies Section
    driver.find_element(By.LINK_TEXT, "Policies").click()
    time.sleep(2)

    # Step 3: Search for a policy overdue by more than 30 days
    driver.find_element(By.ID, "policySearchInput").send_keys("OverduePolicy001")
    driver.find_element(By.ID, "searchBtn").click()
    time.sleep(2)

    # Step 4: Check that the policy is flagged for cancellation
    overdue_flag = driver.find_element(By.XPATH, "//table[@id='policyTable']//tr[1]//td[contains(text(), 'Flagged for Cancellation')]")
    assert overdue_flag is not None, "Policy not flagged as expected."

    print("Test Passed: Policy overdue by >30 days is correctly flagged for cancellation.")

except Exception as e:
    print(f"Test Failed: {e}")

finally:
    driver.quit()
