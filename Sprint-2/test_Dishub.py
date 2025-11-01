import time
import os
from Author_roles import AuthorRoles
from LandingPage import LandingPageWebelements

class TestLandingPage:

    def setup_method(self):
        self.page = LandingPageWebelements()
        self.page.setup_method()
        self.author = AuthorRoles()
        self.author.browser = self.page.browser

    def teardown_method(self):
        self.page.teardown_method()



    def test_login(self):
        time.sleep(5)
        self.page.scroll_page_down()
        self.page.input_email().send_keys("holka.attila@freemail.hu")
        self.page.input_password().send_keys("test1234")
        self.page.button_login().click()
        assert self.page.actual_email() == "holka.attila@freemail.hu"

    def test_recipe_of_the_day(self):
        self.page.recipe_of_the_day()
        assert len(self.page.recipe_of_the_day()) == 3

    def test_create_recipe(self):
        self.test_login()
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
        self.author.image_upload("Sprint-2/sajttorta.jpg")
        self.author.new_recipe_instructions().send_keys(recipe["instructions"])
        self.page.scroll_page_down()
        self.author.button_submit()
