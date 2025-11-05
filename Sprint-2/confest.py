import pytest
import allure

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Ha egy teszt megbukik, automatikusan screenshotot készít az Allure riporthoz."""
    outcome = yield
    report = outcome.get_result()

    # Csak akkor próbál screenshotot készíteni, ha bukott
    if report.failed:
        # 1️⃣ Ha van "self" példány a tesztben (pl. self.page)
        test_instance = getattr(item, "instance", None)

        # 2️⃣ Ellenőrizd, hogy van-e benne browser
        if test_instance and hasattr(test_instance, "page"):
            page = getattr(test_instance, "page", None)
            if page and hasattr(page, "browser"):
                try:
                    allure.attach(
                        page.browser.get_screenshot_as_png(),
                        name=f"Failure_{item.name}",
                        attachment_type=allure.attachment_type.PNG
                    )
                    print(f"[Allure Screenshot] Mentve: {item.name}")
                except Exception as e:
                    print(f"[Allure Screenshot] Hiba a mentéskor: {e}")
