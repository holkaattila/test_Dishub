# import pytest
# import allure
#
# @pytest.hookimpl(hookwrapper=True)
# def pytest_runtest_makereport(item, call):
#     """Ha egy teszt megbukik, automatikusan screenshotot készít az Allure riporthoz."""
#     outcome = yield
#     report = outcome.get_result()
#
#     # Csak akkor próbál screenshotot készíteni, ha bukott
#     if report.failed:
#         # 1️⃣ Ha van "self" példány a tesztben (pl. self.page)
#         test_instance = getattr(item, "instance", None)
#
#         # 2️⃣ Ellenőrizd, hogy van-e benne browser
#         if test_instance and hasattr(test_instance, "page"):
#             page = getattr(test_instance, "page", None)
#             if page and hasattr(page, "browser"):
#                 try:
#                     allure.attach(
#                         page.browser.get_screenshot_as_png(),
#                         name=f"Failure_{item.name}",
#                         attachment_type=allure.attachment_type.PNG
#                     )
#                     print(f"[Allure Screenshot] Mentve: {item.name}")
#                 except Exception as e:
#                     print(f"[Allure Screenshot] Hiba a mentéskor: {e}")
#


import pytest
import allure

# @pytest.hookimpl(hookwrapper=True)
# def pytest_runtest_makereport(item, call):
#     """Automatikusan screenshot készít, ha egy Selenium-teszt FAIL-re fut."""
#     outcome = yield
#     report = outcome.get_result()
#
#     if report.when == "call" and report.failed:
#         driver = getattr(item.instance, "page", None)
#         if driver and hasattr(driver, "browser"):
#             try:
#                 screenshot = driver.browser.get_screenshot_as_png()
#                 allure.attach(
#                     screenshot,
#                     name=f"Screenshot_{item.name}",
#                     attachment_type=allure.attachment_type.PNG
#                 )
#             except Exception as e:
#                 print(f"[WARN] Screenshot készítése nem sikerült: {e}")

import pytest
import allure

@pytest.hookimpl(hookwrapper=True, tryfirst=True) # Tryfirst=True a biztonságosabb futáshoz
def pytest_runtest_makereport(item, call):
    """Automatikusan screenshot készít, ha egy Selenium-teszt FAIL-re fut."""
    outcome = yield
    report = outcome.get_result()

    # Csak akkor készíts képernyőképet, ha a teszt meghívása (call) közben futott hibára
    if report.when == "call" and report.failed:
        # Ellenőrizd, hogy a teszt egy BaseTest (vagy annak leszármazottja)
        # és van-e a tesztpéldánynak `page` attribútuma.
        if hasattr(item.instance, "page"):
            page_object = item.instance.page
            # Ellenőrizd, hogy a page objektumban van-e a tényleges Selenium 'browser' (driver)
            if hasattr(page_object, "browser"):
                try:
                    # A tényleges böngésző (webdriver)
                    browser_driver = page_object.browser

                    # Képernyőkép készítése és Allure-höz csatolása
                    screenshot = browser_driver.get_screenshot_as_png()
                    allure.attach(
                        screenshot,
                        name=f"HibaScreenshot_{item.name}", # Egyedi név a jelentésben
                        attachment_type=allure.attachment_type.PNG
                    )
                    print(f"[INFO] Sikeres képernyőkép csatolás: {item.name}")
                except Exception as e:
                    print(f"[WARN] Screenshot készítése nem sikerült (hibás driver/állapot): {e}")