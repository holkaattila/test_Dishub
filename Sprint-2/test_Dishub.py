import allure
from Author_roles import AuthorRoles
from LandingPage import LandingPageWebelements



class BaseTest:
    """Alaposztály minden teszthez – kezeli a böngészőt."""
    def setup_method(self):
        self.page = LandingPageWebelements()
        self.page.setup_method()
        self.roles = AuthorRoles(self.page)  #  átadjuk a page-et


    def teardown_method(self):
        self.page.teardown_method()

    def login(self, email="holka.attila@freemail.hu", password="test1234"):
        self.page.scroll_page_down()
        self.page.input_email().send_keys(email)
        self.page.input_password().send_keys(password)
        self.page.button_login().click()
        assert self.page.actual_email() == email, "Sikertelen bejelentkezés!"



class TestLandingPage(BaseTest):
    """Landing Page funkciók tesztelése (login nélkül)."""

    @allure.description("Ellenőrzi a nap receptjei mennyiségét")
    def test_recipe_of_the_day(self):
        recipes = self.page.recipe_of_the_day()
        assert len(recipes) == 3, "A napi receptek száma nem 3."

    @allure.description("Regisztráció pozitív ágon, ellenőrzi, hogy átirányít-e az oldal a bejelentkezési oldalra")
    def test_registration(self):
        self.page.registration(
            email="Teszt01@email.com",
            name="tesztuser",
            password="test1234"
        )
        self.page.wait_for_url("authentication")
        assert "authentication" in self.page.browser.current_url, \
            "Regisztráció után nem az authentication oldalra irányított."

    def test_login(self, email="Teszt01@email.com", password="test1234"):
        self.page.scroll_page_down()
        self.page.input_email().send_keys(email)
        self.page.input_password().send_keys(password)
        self.page.button_login().click()
        assert self.page.actual_email() == email, "Sikertelen bejelentkezés!"

    @allure.description("Ellenőrzi, hogy hibás emailcím megadásakor a rendszer a megfelelő hibaüzenetet írja ki.")
    def test_registration_with_invalid_email(self):
        self.page.registration(
            email="Te",
            name="Tesztuser",
            password="test1234"
        )
        assert  self.page.error_message_for_registration() == "The provided email is too short. It should be at least 3 characters."

    @allure.description("Ellenőrzi, hogy hibás név megadásakor a rendszer a megfelelő hibaüzenetet írja ki.")
    def test_registration_with_invalid_name(self):
        self.page.registration(
            email="Tesztuser@teszt.com",
            name="Te",
            password="test1234"
        )
        error = self.page.error_message_for_registration()
        expected = "The provided name is too short. It should be at least 3 characters."
        assert error == expected, f"Nem jelent meg, vagy nem megfelelő a hibaüzenet: {error}"

    @allure.description("Ellenőrzi, hogy hibás jelszó megadásakor a rendszer a megfelelő hibaüzenetet írja ki.")
    def test_registration_with_invalid_password(self):
        self.page.registration(
            email="Tesztuser@teszt.com",
            name="Tester",
            password="te"
        )
        assert self.page.error_message_for_registration() == "Password must contain at least 8 characters, 1 upper case letter, and 1 special character.", \
        "Nem jelenik meg a hibaüzenet"

    @allure.description("Ellenőrzi, hogy hibás emailcím megadásakor a rendszer a megfelelő hibaüzenetet írja ki.")
    def test_login_with_invalid_email(self, email="holka.invalid@freemail.hu", password="test1234"):
        self.page.scroll_page_down()
        self.page.input_email().send_keys(email)
        self.page.input_password().send_keys(password)
        self.page.button_login().click()
        assert self.page.error_message_for_login() == "Invalid username or password. Please try again", \
        "Nem jelenik meg hibaüzenet"


    @allure.description("Ellenőrzi, hogy hibás jelszó megadásakor a rendszer a megfelelő hibaüzenetet írja ki.")
    def test_login_with_invalid_password(self, email="holka.attila@freemail.hu", password="invalid"):
        self.page.scroll_page_down()
        self.page.input_email().send_keys(email)
        self.page.input_password().send_keys(password)
        self.page.button_login().click()
        assert self.page.error_message_for_login() == "Invalid username or password. Please try again", \
        "Nem jelenik meg hibaüzenet"



class TestAuthorFunctions(BaseTest):

    def setup_method(self):
        self.page = LandingPageWebelements()
        self.page.setup_method()
        self.roles = AuthorRoles(self.page)


    @allure.description("Recept létrehozása és a megerősítőüzenet megjelenésének ellenőrzése")
    def test_create_recipe(self):
        self.login()
        message, recipe = self.roles.create_recipe_flow()
        assert message == "Recipe saved successfully.", f"Váratlan üzenet: {message}"
        self.saved_recipe = recipe

    @allure.description("Ellenőrzi, hogy a létrehozott recept megjelenik-e az aktív receptek listájában")
    def test_new_recipe_present(self):
        self.login() 
        recipe = getattr(self, "saved_recipe", self.roles.load_recipe())
        assert self.roles.is_recipe_present_in_active(recipe["Recipe_title"]), \
            f"A recept '{recipe['Recipe_title']}' nem található az aktív receptek között."


    @allure.description("Ellenőrzi, hogy az oldalon a keresés funkcióval elérhető-e az új recept")
    def test_recipe_search(self):
        searched = self.roles.search_new_recipe()
        founded = self.roles.recipe_title_in_search()
        assert searched == founded




