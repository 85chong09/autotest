from playwright.sync_api import Page

class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.inventory_container = ".inventory_container"
        self.sort_dropdown = ".product_sort_container"
        self.add_to_cart_buttons = ".btn_inventory"
        self.shopping_cart_link = ".shopping_cart_link"
    
    def wait_for_page_load(self):
        self.page.locator(self.inventory_container).wait_for()
    
    def sort_by_price_low_to_high(self):
        self.page.select_option(self.sort_dropdown, "lohi")
        self.page.locator(".inventory_item").first.wait_for()
    
    def add_first_two_products_to_cart(self):
        add_buttons = self.page.locator(self.add_to_cart_buttons)
        add_buttons.nth(0).click()
        add_buttons.nth(1).click()
    
    def go_to_cart(self):
        self.page.click(self.shopping_cart_link)
        self.page.locator(".cart_list").wait_for()
        return "cart.html" in self.page.url