from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Change registration1.html to registration2.html to reproduce the bug.
URL = "http://suninjuly.github.io/registration1.html"


def test_registration():
    browser = webdriver.Chrome()
    try:
        browser.get(URL)

        browser.find_element(By.CSS_SELECTOR, "input.first[required]").send_keys("Ivan")
        browser.find_element(By.CSS_SELECTOR, "input.second[required]").send_keys("Petrov")
        browser.find_element(By.CSS_SELECTOR, "input.third[required]").send_keys("ivan@example.com")

        browser.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        welcome = WebDriverWait(browser, 10).until(
            EC.visibility_of_element_located((By.TAG_NAME, "h1"))
        )
        assert welcome.text == "Congratulations! You have successfully registered!"

    finally:
        browser.quit()


if __name__ == "__main__":
    test_registration()
