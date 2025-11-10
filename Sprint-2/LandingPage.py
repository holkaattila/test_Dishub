import time
import os
import mysql.connector
from selenium import webdriver
from selenium.common import TimeoutException
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



URL = 'http://localhost:4200/landing-page'

class LandingPageWebelements(object):
    def setup_method(self):
        options = Options()
        options.add_experimental_option("detach", True)
        options.add_argument("--incognito")
        options.add_argument("--headless")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        self.browser = webdriver.Chrome(options=options)
        self.browser.maximize_window()
        self.browser.get(URL)
        self.browser.set_window_size(1200, 1200)

    def teardown_method(self):
        self.browser.quit()

    def menu(self):
        return WebDriverWait(self.browser, 5).until(EC.element_to_be_clickable((By.XPATH, '//div[@class="inner"]'))).click()

    def recipes(self):
        return WebDriverWait(self.browser, 5).until(EC.element_to_be_clickable((By.ID, "recipe-list-link")))

    def home(self):
        return WebDriverWait(self.browser, 5).until(EC.element_to_be_clickable((By.ID, "landing-page-link")))

    def profile(self):
        return WebDriverWait(self.browser, 10).until(EC.element_to_be_clickable((By.XPATH, '//li[text()="Profile"]'))).click()

    def contact(self):
        return WebDriverWait(self.browser,5).until(EC.element_to_be_clickable((By.ID, "contact")))


    def filter(self):
        return WebDriverWait(self.browser, 5).until(EC.presence_of_element_located((By.ID, "filter-form-link")))

    def input_search_(self):
        search_input = WebDriverWait(self.browser, 10).until(
            EC.element_to_be_clickable((By.XPATH, '//input[@placeholder="Search"]'))
        )
        self.browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", search_input)
        return search_input

    def button_search(self):
        return WebDriverWait(self.browser, 5).until(EC.presence_of_element_located((By.XPATH, '//button[@class="btn-search"]')))

    def input_email(self):
        email = WebDriverWait(self.browser, 5).until(
            EC.presence_of_element_located((By.ID, "email"))
        )
        self.browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", email)
        return email

    def input_password(self):
        return WebDriverWait(self.browser, 5).until(EC.presence_of_element_located((By.ID, "password")))

    def button_login(self):
        button = WebDriverWait(self.browser, 10).until(
            EC.element_to_be_clickable((By.XPATH, '//button[text()="Login"]')))

        self.browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", button)
        time.sleep(0.5)
        return button

    def button_sign_up(self):
        return WebDriverWait(self.browser, 5).until(EC.element_to_be_clickable((By.XPATH, '//button[text()="Sign Up"]')))

    def input_name(self):
        return WebDriverWait(self.browser, 5).until(EC.presence_of_element_located((By.ID, "name")))

    def button_submit_new_user(self):
        button = WebDriverWait(self.browser, 10).until(
            EC.element_to_be_clickable((By.XPATH, '//button[text()="Submit"]'))
        )
        self.browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", button)
        time.sleep(0.5)
        button.click()

    def scroll_page_down(self):
        self.browser.find_element("tag name", "body").send_keys(Keys.PAGE_DOWN)

    def recipe_of_the_day(self):
        return WebDriverWait(self.browser, 15).until(EC.presence_of_all_elements_located((By.XPATH, '//img[@class="recipe-of-day__img"]')))


    def actual_email(self):
        return WebDriverWait(self.browser,5).until(EC.visibility_of_element_located((By.XPATH, '//p[@class="text-muted"]'))).text

    def registration(self, email, name, password):
        time.sleep(1)
        sign_up = self.button_sign_up()
        actions = ActionChains(self.browser)
        actions.scroll_to_element(sign_up).perform()
        time.sleep(0.5)
        sign_up.click()
        self.input_name().send_keys(name)
        self.input_email().send_keys(email)
        self.input_password().send_keys(password)
        self.button_submit_new_user()


        host = "127.0.0.1"

        database = "blog"

        try:
            time.sleep(3)
            conn = mysql.connector.connect(
                host=host,
                user="root",
                password="test1234",
                database=database
            )
            cursor = conn.cursor()
            cursor.execute("UPDATE user SET enabled = 1 WHERE LOWER(email) = LOWER(%s);", (email,))
            print(f"[DEBUG] Rows affected: {cursor.rowcount}")
            conn.commit()
            time.sleep(3)
            print(f"[INFO] User '{email}' enabled successfully in database '{database}'.")
        except mysql.connector.Error as err:
            print(f"[ERROR] Database update failed: {err}")
        finally:
            if 'conn' in locals() and conn.is_connected():
                cursor.close()
                conn.close()


    def wait_for_url(self, expected_url, timeout=10):
        WebDriverWait(self.browser, timeout).until(lambda driver: expected_url in driver.current_url)

    def error_message_for_registration(self):
        """Visszaadja a regisztrációs hibaüzenet szövegét, ha van, különben None-t."""
        try:
            message = WebDriverWait(self.browser, 5).until(
                EC.visibility_of_element_located((By.TAG_NAME, "small"))
            )
            text = message.text
            return text if text else None
        except TimeoutException:
            return None

    def error_message_for_login(self):
        message = WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located((By.XPATH, '//div[@class="is-invalid text-danger ng-star-inserted"]'))
        )
        # Görgetés a hibaüzenethez, hogy látható legyen
        self.browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", message)
        return message.text



