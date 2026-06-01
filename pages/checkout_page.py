from pages.base_page import BasePage
from selenium.webdriver.common.by import By



class CheckoutPage(BasePage):
    CHECKOUT_BUTTON = (By.ID,"checkout")
    FIRST_NAME  =(By.ID,"first-name")
    LAST_NAME   = (By.ID,"last-name")
    ZIP_CODE    = (By.ID,"postal-code")
    CONTINUE_BUTTON = (By.ID,"continue")
    FINISH_BUTTON= (By.ID,"finish")
    SUCCESS_MESSAGE = (By.CLASS_NAME, "complete-header")
    MENU_PAGE =(By.ID,"react-burger-menu-btn")
    LOGOUT_SIDEBAR= (By.ID, "logout_sidebar_link")

    def click_checkout(self):
        self.click(self.CHECKOUT_BUTTON)

    def enter_customer_information(self,first,last,postal):
        self.type(self.FIRST_NAME,first)
        self.type(self.LAST_NAME,last)
        self.type(self.ZIP_CODE,postal)
    
    def click_continue(self):
        self.click(self.CONTINUE_BUTTON)
    
    def click_finish(self):
        self.click(self.FINISH_BUTTON)
    
    def get_success_message(self):
        return self.get_text(self.SUCCESS_MESSAGE)
    
    def click_menu_button(self):
        self.click(self.MENU_PAGE)

    def click_logout_sidebar_button(self):
        self.click(self.LOGOUT_SIDEBAR)

    