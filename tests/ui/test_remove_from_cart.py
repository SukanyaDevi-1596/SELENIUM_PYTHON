from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


import pytest
@pytest.mark.smoke


def test_remove_from_cart(driver):
    
     login = LoginPage(driver)
     inventory=InventoryPage(driver)
     cart=   CartPage(driver)
    
     login.open()
     login.login("standard_user","secret_sauce")

     products = [
    "sauce-labs-backpack",
     ]

     for product in products:
            inventory.add_item_to_cart(product)

     cart.go_to_cart()

     cart.remove_item("sauce-labs-backpack")

     assert cart.get_cart_items_count()== 0
   
