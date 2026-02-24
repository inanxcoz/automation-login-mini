import pytest
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from utils.screenshot import take_screenshot

# ==============================
# DRIVER FIXTURE
# ==============================
@pytest.fixture
def driver(request):
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(5)

    # Attach driver ke test node
    request.node.driver = driver

    yield driver

    driver.quit()

# ==============================
# HOOK FOR SCREENSHOT + HTML REPORT
# ==============================
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    # Simpan report ke item
    setattr(item, "rep_" + rep.when, rep)

    # Screenshot hanya saat gagal di tahap call
    if rep.when == "call" and rep.failed:
        driver = getattr(item, "driver", None)
        if driver:
            file_path = take_screenshot(driver, item.name)
            print(f"\nScreenshot saved at: {file_path}")

            # Jika pakai pytest-html, attach screenshot ke report
            if item.config.pluginmanager.hasplugin("html"):
                extra = getattr(rep, "extra", [])
                from pytest_html import extras
                extra.append(extras.image(file_path))
                rep.extra = extra