from pages.base_page import BasePage
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

import pytest

@pytest.mark.smoke

def test_retail_smoke_flow(driver):
    login = LoginPage(driver)
    inventory=InventoryPage(driver)
    cart= CartPage(driver)
    checkout=CheckoutPage(driver)
    #log in
    login.open()
    login.login("standard_user","secret_sauce")
    
    #validating inventory page
    assert "inventory" in driver.current_url

    #add 3 items in to the cart
    inventory.add_item_to_cart("sauce-labs-backpack")
    inventory.add_item_to_cart("sauce-labs-bike-light")
    inventory.add_item_to_cart("sauce-labs-bolt-t-shirt")

    #Validate cart count = 3
    

    assert inventory.get_cart_count() == "3"

    cart.go_to_cart()
    # removing 1 item from the cart
    cart.remove_item("sauce-labs-backpack")
    assert cart.get_cart_items_count() == 2


    #checkout_complete_order_click_finish
    checkout.click_checkout()
    checkout.enter_customer_information("john","rogers","35244")
    checkout.click_continue()
    checkout.click_finish()

    # Validate order success
    
    assert checkout.get_success_message() == "Thank you for your order!"

    # LOG OUT PROCESS

    checkout.click_menu_button()
    checkout.click_logout_sidebar_button()
    
