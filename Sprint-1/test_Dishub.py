from LandingPage import LandingPageWebelements

class TestLandingPage:

    def setup_method(self):
        self.page = LandingPageWebelements()
        self.page.setup_method()

    def teardown_method(self):
        self.page.teardown_method()

    def test_recipes(self):
        self.page.recipes().click()
