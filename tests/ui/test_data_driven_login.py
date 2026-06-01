import pytest
from pages.login_page import LoginPage
from utilities.data_loader import load_test_data

test_data = load_test_data("testdata/users.json")

@pytest.mark.parametrize("user",test_data)

def test_login_scenarios(driver,user):

    login= LoginPage(driver)
    login.open()
    login.login(user["username"],
                user["password"])
    
    if user["valid"]:
        
        assert "inventory" in driver.current_url
    else:
        assert "Epic sadface" in login.get_error_message()
        
