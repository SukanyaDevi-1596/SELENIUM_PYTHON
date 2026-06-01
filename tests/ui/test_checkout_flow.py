from pages.base_page import BasePage
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

import pytest
@pytest.mark.smoke

def test_checkout_flow(driver):

    login= LoginPage(driver)
    inventory= InventoryPage(driver)
    cart= CartPage(driver)
    checkout=CheckoutPage(driver)

    login.open()
    login.login("standard_user","secret_sauce")

    products = [
    "sauce-labs-fleece-jacket"]

    for product in products:
            inventory.add_item_to_cart(product)
    cart.go_to_cart()
    checkout.click_checkout()
    checkout.enter_customer_information("devi","bokka","35244")
    checkout.click_continue()
    checkout.click_finish()

    assert checkout.get_success_message() == "Thank you for your order!"
