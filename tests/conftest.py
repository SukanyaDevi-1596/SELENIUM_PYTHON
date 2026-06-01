import pytest
import os

from utilities.driver_factory import DriverFactory


@pytest.fixture
def driver():

    driver = DriverFactory.get_driver()

    yield driver

    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        driver = item.funcargs.get("driver")

        if driver:

            screenshots_dir = "reports/screenshots"

            os.makedirs(screenshots_dir, exist_ok=True)

            file_name = f"{item.name}.png"

            screenshot_path = os.path.join(
                screenshots_dir,
                file_name
            )

            driver.save_screenshot(screenshot_path)