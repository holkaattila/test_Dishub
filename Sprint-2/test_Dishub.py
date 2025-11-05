import time

import allure
import pytest
from Author_roles import AuthorRoles
from LandingPage import LandingPageWebelements

@pytest.fixture(scope="class")
def logged_in_browser(request): # Böngésző indítása
    page = LandingPageWebelements()
    page.setup_method()
    author = AuthorRoles()
    author.browser = page.browser

    Teszt_email = "holka.attila@freemail.hu"
    Teszt_password = "test1234"

    page.scroll_page_down()     # Bejelentkezés
    page.input_email().send_keys(Teszt_email)
    page.input_password().send_keys(Teszt_password)
    page.button_login().click()
    assert page.actual_email() == Teszt_email # Ellenőrzés

    request.cls.page = page     # Állapot átadása a tesztosztálynak
    request.cls.author = author

    yield
    page.teardown_method()      # Böngésző bezárása az összes teszt után




class TestLandingPage:
    page: LandingPageWebelements
    author: AuthorRoles


    def test_recipe_of_the_day(self):
        page = LandingPageWebelements()
        page.setup_method()

        recipes = page.recipe_of_the_day()
        assert len(recipes) == 3
        page.teardown_method()


    def test_registration(self):
        self.page = LandingPageWebelements()
        self.page.setup_method()

        self.page.registration(email = "Teszt@email.com", name = "tesztuser", password="test1234")

    # @allure.
    @pytest.mark.usefixtures("logged_in_browser")
    def test_create_recipe(self):
        self.page.menu()
        self.author.new_recipe()
        recipe = self.author.load_recipe()
        self.author.new_recipe_title().send_keys(recipe["Recipe_title"])
        self.author.new_recipe_subtitle().send_keys(recipe["Subtitle"])
        self.author.new_recipe_category(recipe["Category"])
        self.author.new_recipe_preparation_time().send_keys(recipe["preparation_Time"])
        self.author.new_recipe_difficulty(recipe["select_difficulty"]).click()
        self.author.new_recipe_cost(recipe["select_cost"]).click()
        self.page.scroll_page_down()
        self.author.add_all_ingredients(recipe["ingredients"])
        self.author.image_upload("sajttorta.jpg")
        self.author.new_recipe_instructions().send_keys(recipe["instructions"])
        self.page.scroll_page_down()
        self.page.scroll_page_down()
        self.author.button_submit()
        message = self.author.succes_message()
        assert message == "Recipe saved successfully.", f"Unexpected message: {message}"
        self.page.menu()
        time.sleep(1)
        self.page.profile()
        self.author.button_my_active_recipes()
        active_titles = self.author.list_of_active_recipes()
        assert recipe["Recipe_title"] in active_titles,\
        f"A recept '{recipe['Recipe_title']}' nem található az aktív receptek között: {active_titles}"


