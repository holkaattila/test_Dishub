import pytest
import allure

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Ha egy teszt megbukik, automatikusan screenshotot készít az Allure riporthoz."""
    outcome = yield
    report = outcome.get_result()

    # Csak akkor készít képet, ha a teszt bukott és van böngésző a contextben
    if report.failed and hasattr(item.cls, "page"):
        page = getattr(item.cls, "page", None)
        if page and hasattr(page, "browser"):
            try:
                allure.attach(
                    page.browser.get_screenshot_as_png(),
                    name=f"Failure_{item.name}",
                    attachment_type=allure.attachment_type.PNG
                )
            except Exception as e:
                print(f"[Allure Screenshot] Hiba a screenshot mentésekor: {e}")
