# import os
# import datetime
#
# def save_screenshot(driver, test_name: str):
#     """Képernyőkép mentése a Sprint-2/screenshots mappába."""
#     timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
#     folder = os.path.join(os.path.dirname(__file__), "screenshots")
#     os.makedirs(folder, exist_ok=True)
#     file_path = os.path.join(folder, f"{test_name}_{timestamp}.png")
#
#     try:
#         driver.save_screenshot(file_path)
#         print(f"[✅] Screenshot mentve: {file_path}")
#     except Exception as e:
#         print(f"[⚠️] Screenshot mentése sikertelen: {e}")


import pytest
import allure


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    """
    Automatikusan készít képernyőképet, ha egy teszt bukik, és csatolja az Allure jelentéshez.
    """
    # 1. Engedélyezi a teszt futását és rögzíti az eredményt
    outcome = yield
    report = outcome.get_result()

    # 2. Ellenőrizzük, hogy a teszt a 'call' fázisban futott-e hibára
    if report.when == "call" and report.failed:

        # 3. Megpróbáljuk elérni a WebDriver (böngésző) objektumot
        # Minden tesztosztályod a BaseTest-ből örököl, ahol a driver a self.page.browser
        if hasattr(item.instance, "page"):
            page_object = item.instance.page
            if hasattr(page_object, "browser"):
                try:
                    browser_driver = page_object.browser

                    # 4. Képernyőkép készítése PNG formátumban
                    screenshot = browser_driver.get_screenshot_as_png()

                    # 5. Csatolás az Allure jelentéshez
                    allure.attach(
                        screenshot,
                        name=f"Hiba_Screenshot_{item.name}",
                        attachment_type=allure.attachment_type.PNG
                    )
                    print(f"\n[INFO] Képernyőkép csatolva: {item.name}")
                except Exception as e:
                    # Hiba esetén, pl. ha a böngésző időközben bezáródott (pl. setup/teardown hiba)
                    print(f"\n[WARN] Hiba a képernyőkép készítésekor: {e}")