from utilities.driver_factory import DriverFactory

def test_open_google():

    driver=DriverFactory.get_driver()
    driver.get("https://www.google.com")
    assert "Google" in driver.title
    driver.quit()