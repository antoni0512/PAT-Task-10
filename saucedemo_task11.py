from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time


def main():
    # Launch browser
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()

    try:
        # Launch URL
        driver.get("https://www.saucedemo.com/")

        # Login
        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        # Small wait for page load
        time.sleep(2)

        # 1. Get title of the webpage
        page_title = driver.title
        print("Webpage Title:", page_title)

        # 2. Get current URL of the webpage
        current_url = driver.current_url
        print("Current URL:", current_url)

        # 3. Extract entire visible text content of webpage
        webpage_text = driver.find_element(By.TAG_NAME, "body").text

        # Save into text file
        with open("Webpage_task_11.txt", "w", encoding="utf-8") as file:
            file.write("Title of the webpage:\n")
            file.write(page_title + "\n\n")

            file.write("Current URL of the webpage:\n")
            file.write(current_url + "\n\n")

            file.write("Visible text content of the webpage:\n")
            file.write(webpage_text)

        print("Text content saved successfully in Webpage_task_11.txt")

    finally:
        driver.quit()


if __name__ == "__main__":
    main()