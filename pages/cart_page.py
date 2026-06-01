from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):

    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")
    REMOVE_ITEM =(By.ID,"remove-sauce-labs-backpack")
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    CLASS_REMOVE_ITEM = (By.CLASS_NAME,"cart_button")

    def go_to_cart(self):
        self.click(self.CART_ICON)

    #remove 1 item
    def remove_item(self, product_name):

            locator = (
            By.ID,
            f"remove-{product_name}"
      )
            self.click(locator)

    #remove all items

    def remove_all_items(self):

        while len(self.driver.find_elements(*self.CLASS_REMOVE_ITEM))>0 :
             self.driver.find_elements(*self.CLASS_REMOVE_ITEM)[0].click()





    # get cart items count

    def get_cart_items_count(self):

        return len(
        self.driver.find_elements(*self.CART_ITEMS)
    )

    def is_cart_firstcount(self):
        elements = self.driver.find_elements(*self.CART_BADGE)
        return len(elements) == 3
        
        def is_cart_secondcount(self):
            elements = self.driver.find_elements(*self.CART_BADGE)
            return len(elements) == 2

