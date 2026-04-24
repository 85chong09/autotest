from playwright.sync_api import Page

class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.cart_list = ".cart_list"
        self.remove_buttons = ".cart_button"
        self.burger_menu = ".bm-burger-button"
        self.logout_link = "#logout_sidebar_link"
    
    def wait_for_page_load(self):
        self.page.locator(self.cart_list).wait_for()
    
    def clear_cart(self):
        while True:
            remove_button = self.page.locator(self.remove_buttons).first
            try:
                remove_button.wait_for(timeout=5000)
                remove_button.click()
            except:
                break
    
    def logout(self):
        self.page.click(self.burger_menu)
        self.page.locator(self.logout_link).wait_for()
        self.page.click(self.logout_link)
        self.page.locator("#login-button").wait_for()
        return self.page.url == "https://www.saucedemo.com/"