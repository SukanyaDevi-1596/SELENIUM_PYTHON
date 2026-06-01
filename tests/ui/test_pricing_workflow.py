
from pages.base_page import BasePage
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from selenium.webdriver.common.by import By

import pytest
@pytest.mark.smoke

def  test_pricing_workflow(driver):

        login = LoginPage(driver)
        inventory = InventoryPage(driver)

        login.open()
        login.login("standard_user","secret_sauce")
    
         #validating inventory page
        assert "inventory" in driver.current_url

        inventory.click_on_filter()

       
        # selecting the sort_price_low_to_high
        inventory.select_sort_option("Price (low to high)")

        #validate the prices if they are actually low to high
        
        prices = inventory.get_all_product_prices()

        # python sorted function sorts the array and the assert verifies if the existing are equal
        assert prices == sorted(prices)



    


