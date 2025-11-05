import pytest
import allure

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Ha egy teszt megbukik, automatikusan screenshotot készít az Allure riporthoz."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        # Először próbáljuk meg az instance-ot (ez a konkrét tesztpéldány)
        instance = getattr(item, "instance", None)
        driver = None

        if instance:
            # 1️⃣ Közvetlenül self.browser
            if hasattr(instance, "browser"):
                driver = instance.browser
            # 2️⃣ Vagy self.page.browser
            elif hasattr(instance, "page") and hasattr(instance.page, "browser"):
                driver = instance.page.browser

        if driver:
            try:
                png = driver.get_screenshot_as_png()
                allure.attach(
                    png,
                    name=f"Failure_{item.name}",
                    attachment_type=allure.attachment_type.PNG
                )
            except Exception as e:
                print(f"[Allure Screenshot] Hiba a screenshot mentésekor: {e}")
