from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/login")

# Fill username
driver.find_element("id", "username").send_keys("tomsmith")

# Fill password
driver.find_element("id", "password").send_keys("SuperSecretPassword!")

# Click Login button
driver.find_element("css selector", "button[type='submit']").click()

# Pause so you can see the result
input("Press Enter to close the browser...")

driver.quit()