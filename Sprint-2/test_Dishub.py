import time

from LandingPage import LandingPageWebelements

class TestLandingPage:

    def setup_method(self):
        self.page = LandingPageWebelements()
        self.page.setup_method()

    def teardown_method(self):
        self.page.teardown_method()

    # def test_recipes(self):
    #     self.page.recipes().click()

    def test_login(self):
        time.sleep(5)
        self.page.scroll_page_down()
        self.page.input_email().send_keys("holka.attila@freemail.hu")
        self.page.input_password().send_keys("test1234")
        self.page.button_login().click()
        assert self.page.actual_email() == "holka.attila@freemail.hu"
