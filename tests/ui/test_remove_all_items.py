


from pages.login_page import LoginPage
from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage

import pytest

@pytest.mark.smoke


def  test_remove_all_items(driver):

        login = LoginPage(driver)
        inventory = InventoryPage(driver)
        cart= CartPage(driver)

        login.open()
        login.login("standard_user","secret_sauce")
    
         #validating inventory page
        assert "inventory" in driver.current_url


    
    
        products = [
    "sauce-labs-backpack",
    "sauce-labs-onesie",
    "sauce-labs-fleece-jacket"]

        for product in products:
            inventory.add_item_to_cart(product)


    # Open cart
        cart.go_to_cart()
        
    #    assert "cart" in driver.current_url

      

    # Remove all items

        cart.remove_all_items()

    
    # Validate cart empty

        assert     cart.get_cart_items_count() == 0
