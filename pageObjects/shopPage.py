from selenium.webdriver.common.by import By

from .checkout_confirmation import Checkout_Confirmation
from utils.browserutils import BrowserUtils


class ShopPage(BrowserUtils):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        # Robust locators for the ProtoCommerce site
        self.shop_link = (By.XPATH, "//a[contains(@href,'shop')]")
        self.product_cards = (By.CSS_SELECTOR, ".card.h-100")
        self.Checkout_button = (By.CSS_SELECTOR, "a[class*='btn-primary']")

    def add_products_to_cart(self, product_name):
        # Find all product cards
        products = self.driver.find_elements(*self.product_cards)

        for product in products:
            # Using CSS selectors for more reliable relative lookups
            productName = product.find_element(By.CSS_SELECTOR, "h4.card-title a").text
            if productName == product_name:
                product.find_element(By.CSS_SELECTOR, "button.btn-info").click()
                break # Exit loop once product is added

    def goToCart(self):
        self.driver.find_element(*self.Checkout_button).click()
        return Checkout_Confirmation(self.driver)
