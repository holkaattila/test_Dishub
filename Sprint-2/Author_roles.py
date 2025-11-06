import time

from selenium.common import TimeoutException

from LandingPage import LandingPageWebelements
import json
import os
from pathlib import Path

from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains



class AuthorRoles(LandingPageWebelements):

    def __init__(self, page: LandingPageWebelements):
        """
        Author szerepkörhöz tartozó funkciók.
        A page paraméter a LandingPageWebelements példány,
        amin keresztül elérhető a böngésző.
        """
        self.page = page
        self.browser = page.browser

    def new_recipe(self):
        return WebDriverWait(self.browser, 5).until(EC.element_to_be_clickable((By.ID, "recipe-form-link"))).click()

    def new_recipe_title(self):
        return WebDriverWait(self.browser, 5).until(EC.element_to_be_clickable((By.ID, "title")))

    def new_recipe_subtitle(self):
        return WebDriverWait(self.browser, 5).until(EC.element_to_be_clickable((By.ID, "subtitle")))

    def new_recipe_category(self, category_name):
        categories = WebDriverWait(self.browser, 5).until(EC.element_to_be_clickable((By.ID, "categoryId")))
        Select(categories).select_by_visible_text(category_name)

    def new_recipe_preparation_time(self):
        return WebDriverWait(self.browser, 5).until(EC.element_to_be_clickable((By.ID, "preparation-time")))

    def new_recipe_difficulty(self, difficult_level):
        diff = WebDriverWait(self.browser, 5).until(EC.element_to_be_clickable((By.XPATH, f'//label[text()="{difficult_level}"]')))
        actions = ActionChains(self.browser)
        actions.move_to_element(diff).pause(0.3).click().perform()
        return diff

    def new_recipe_cost(self, cost_level):
        return WebDriverWait(self.browser, 5).until(EC.element_to_be_clickable((By.XPATH, f'//label[@for="{cost_level}"]')))


    def new_recipe_ingredients(self):
        return WebDriverWait(self.browser, 5).until(EC.element_to_be_clickable((By.ID, "ingredients")))

    def new_recipe_add_ingredients(self):
        return WebDriverWait(self.browser,5).until(EC.visibility_of_element_located((By.XPATH, '//button[text()="Add"]')))

    def new_recipe_input_image(self):
        return WebDriverWait(self.browser, 5).until(EC.element_to_be_clickable((By.ID, "image")))

    from pathlib import Path

    def image_upload(self, file_name="Sprint-2/sajttorta.jpg"):
        file_path = str(Path(file_name).resolve())
        print("Uploading image from:", file_path)  # Debug
        upload_input = WebDriverWait(self.browser, 5).until(
            EC.element_to_be_clickable((By.ID, 'image'))
        )
        upload_input.send_keys(file_path)

    def new_recipe_instructions(self):
        return WebDriverWait(self.browser, 5).until(EC.element_to_be_clickable((By.ID, "description")))

    def load_recipe(self,file_name="Mintarecept.json"):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(base_dir, file_name)
        print("Looking for recipe file at:", file_path)
        with open(file_path, encoding="utf-8") as f:
            return json.load(f)

    def add_all_ingredients(self, ingredients_list):
        for ingredient in ingredients_list:
            self.new_recipe_ingredients()
            self.new_recipe_ingredients().clear()
            self.new_recipe_ingredients().send_keys(ingredient)

            self.browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", self.new_recipe_add_ingredients())
            time.sleep(0.5)
            self.new_recipe_add_ingredients().click()

    def button_submit(self):
        button = WebDriverWait(self.browser, 10).until(
            EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Submit")]'))
        )
        self.browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", button)
        time.sleep(0.5)  # kis várakozás a scroll után
        button.click()


    def succes_message(self):
        message_locator = (By.ID, "message")
        WebDriverWait(self.browser, 5).until(EC.visibility_of_element_located(message_locator))
        message_text = self.browser.find_element(*message_locator).text
        return message_text


    def button_my_active_recipes(self):
        return WebDriverWait(self.browser, 5).until(EC.element_to_be_clickable((By.XPATH, '//p[text()="My Active Recipes"]'))).click()

    def list_of_active_recipes(self):
        recipes = WebDriverWait(self.browser, 15).until(EC.visibility_of_all_elements_located((By.XPATH, '//td[@class="col-5"]')))
        return [r.text.strip() for r in recipes]


    def create_recipe_flow(self):
        """Teljes folyamat egy új recept létrehozásához és mentéséhez."""
        self.menu()
        self.new_recipe()

        recipe = self.load_recipe()
        self.new_recipe_title().send_keys(recipe["Recipe_title"])
        self.new_recipe_subtitle().send_keys(recipe["Subtitle"])
        self.new_recipe_category(recipe["Category"])
        self.new_recipe_preparation_time().send_keys(recipe["preparation_Time"])
        self.new_recipe_difficulty(recipe["select_difficulty"]).click()
        self.new_recipe_cost(recipe["select_cost"]).click()

        self.scroll_page_down()
        self.add_all_ingredients(recipe["ingredients"])
        self.image_upload("sajttorta.jpg")
        self.new_recipe_instructions().send_keys(recipe["instructions"])

        self.scroll_page_down()
        self.button_submit()
        message = self.succes_message()

        return message, recipe


    def is_recipe_present_in_active(self, recipe_title: str) -> bool:
        """Ellenőrzi, hogy a recept megjelenik-e az aktív receptek között."""
        self.menu()
        time.sleep(1)
        self.profile()
        self.button_my_active_recipes()
        active_titles = self.list_of_active_recipes()
        return recipe_title in active_titles

    from selenium.common.exceptions import TimeoutException
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.common.by import By


    def is_recipe_present_in_search(self, recipe_title: str) -> bool:
        """
        Megkeresi a megadott recept nevét a keresőmező segítségével.
        Visszatér True-val, ha a recept megjelenik a találatok között.
        """
        search_input = self.page.input_search_()
        search_input.clear()
        search_input.send_keys(recipe_title)
        self.page.button_search().click()

        # Várunk, amíg betöltődnek a találatok
        try:
            WebDriverWait(self.browser, 10).until(
                EC.presence_of_element_located((By.XPATH, '//div[contains(@class, "recipe-list")]'))
            )

            # Most megnézzük, van-e a cím a találatokban
            elements = self.browser.find_elements(By.XPATH, f'//*[contains(text(), "{recipe_title}")]')
            return len(elements) > 0
        except TimeoutException:
            print(f"[WARN] A keresés nem adott vissza találatot {recipe_title} névre.")
            return False

