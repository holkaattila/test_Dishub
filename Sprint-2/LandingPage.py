from selenium import webdriver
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
        self.browser = webdriver.Chrome(options=options)
        self.browser.maximize_window()
        self.browser.get(URL)
        self.browser.set_window_size(1200, 1000)

    def teardown_method(self):
        pass
        #self.browser.quit()

    def recipes(self):
        return WebDriverWait(self.browser, 5).until(EC.presence_of_element_located((By.ID, "recipe-list-link")))

    def landing(self):
        return WebDriverWait(self.browser, 5).until(EC.presence_of_element_located((By.ID, "landing-page-link")))

    def authentication(self):
        return WebDriverWait(self.browser, 5).until(EC.presence_of_element_located((By.ID, "auth")))

    def filter(self):
        return WebDriverWait(self.browser, 5).until(EC.presence_of_element_located((By.ID, "filter-form-link")))

    def profile(self):
        return WebDriverWait(self.browser, 5).until(EC.presence_of_element_located((By.ID, "user-profile")))

    def input_search_(self):
        return WebDriverWait(self.browser, 5).until(EC.presence_of_element_located((By.XPATH, '//input[@placeholder="Search"]')))

    def button_search(self):
        return WebDriverWait(self.browser, 5).until(EC.presence_of_element_located((By.XPATH, '//button[@class="btn-search"]')))

    def input_email(self):
        return WebDriverWait(self.browser, 5).until(EC.presence_of_element_located((By.ID, "email")))

    def input_password(self):
        return WebDriverWait(self.browser, 5).until(EC.presence_of_element_located((By.ID, "password")))

    def button_login(self):
        return WebDriverWait(self.browser, 5).until(EC.presence_of_element_located((By.XPATH, '//button[text()="Login"]')))

    def button_sign_up(self):
        return WebDriverWait(self.browser, 5).until(EC.element_to_be_clickable((By.XPATH, '//button[text()="Sign Up"]')))

    def input_name(self):
        return WebDriverWait(self.browser, 5).until(EC.presence_of_element_located((By.ID, "name")))

    # def get_email(self):
    #     self.browser.get("https://10minutemail.com/")
    #     WebDriverWait(self.browser, 5).until(EC.element_to_be_clickable((By.XPATH, '//p[text()="Beleegyezés"]'))).click()
    #     return WebDriverWait(self.browser, 5).until(EC.element_to_be_clickable((By.XPATH, '//span[@class="copy_icon"]'))).click()

    def scroll_page_down(self):
        self.browser.find_element("tag name", "body").send_keys(Keys.PAGE_DOWN)


    def actual_email(self):
        return WebDriverWait(self.browser,5).until(EC.visibility_of_element_located((By.XPATH, '//p[@class="text-muted"]'))).text