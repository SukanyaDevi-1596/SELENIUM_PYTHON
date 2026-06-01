from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage

class InventoryPage(BasePage):
    ADD_TO_CART_BUTTON_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
    ADD_TO_CART_BUTTON_BIKELIGHT = (By.ID,"add-to-cart-sauce-labs-bike-light")
    ADD_TO_CART_BUTTON_BOLTTSHIRT = (By.ID,"add-to-cart-sauce-labs-bolt-t-shirt")
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")
    REMOVE_ITEM =(By.ID,"remove-sauce-labs-backpack")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    FILTER_ICON = (By.CLASS_NAME, "product_sort_container")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")

    def add_item_to_cart_1(self):
        self.click(self.ADD_TO_CART_BUTTON_BACKPACK)
    
    def add_item_to_cart_2(self):
        self.click(self.ADD_TO_CART_BUTTON_BIKELIGHT)

    def add_item_to_cart_3(self):
        self.click(self.ADD_TO_CART_BUTTON_BOLTTSHIRT)

    #FUNC: ADD ITEM TO CART
         
    def add_item_to_cart(self, product_name):

        locator = (
                    By.ID,
                        f"add-to-cart-{product_name}"
                    )
        self.click(locator)
    
    #FUNC: CLICK ON FILTER ICON

    def click_on_filter(self):
        self.click(self.FILTER_ICON)

    #FUNC : product prices comparison

    def get_all_product_prices(self):
        price_elements = self.driver.find_elements(*self.PRODUCT_PRICES)

        prices= []

        for element in price_elements:

            price_text = element.text

            cleaned_price = price_text.replace("$","")
            prices.append(float(cleaned_price))

        return prices
    
    
        


    #FUNC: select_sort_option()

    def select_sort_option(self,visible_text):
        dropdown = Select(
            self.driver.find_element(*self.FILTER_ICON)
        )

        dropdown.select_by_visible_text(visible_text)

    #FUNC: ADD ITEM TO CART
         
    def add_item_to_cart(self, product_name):

        locator = (
            By.ID,
            f"add-to-cart-{product_name}"
        )
        self.click(locator)

    #FUNC: COUNT THE ITEM IN CART FROM INVENTORY PAGE
    def get_cart_count(self):
        return self.get_text(self.CART_BADGE) 
    

    

