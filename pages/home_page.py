from typing import List
from pages.base_page import BasePage


class HomePage(BasePage):
    
    URL = "https://qa-tipalti-assignment.tipalti-pg.com/index.html"
    
    MENU_BUTTON = 'a[href="#menu"]'
    MENU_CONTAINER = "#menu"
    MENU_ITEMS = "#menu li a"
    NAME_INPUT = "#name"
    EMAIL_INPUT = "#email"
    MESSAGE_TEXTAREA = "#message"
    SEND_BUTTON = 'input[type="submit"]'
    
    def open(self) -> None:
        self.navigate_to(self.URL)
    
    def click_menu_button(self) -> None:
        self.page.locator(self.MENU_BUTTON).first.click()

    def get_menu_items(self) -> List[str]:
        all_items = self.get_all_text_contents(self.MENU_ITEMS)
        dog_items = [item.strip() for item in all_items if item.strip() and item.strip() not in ["Menu"]]
        return dog_items
    
    def validate_menu_item_exists(self, menu_item: str, menu_items: List[str]) -> bool:
        return menu_item in menu_items
    
    def click_menu_item_by_text(self, menu_item: str) -> None:
        self.page.locator("#menu li a").filter(has_text=menu_item).click()
        self.page.wait_for_load_state("networkidle")
    
    def fill_contact_form(self, name: str, email: str, message: str) -> None:
        self.wait_for_selector(self.NAME_INPUT)
        self.fill(self.NAME_INPUT, name)
        self.fill(self.EMAIL_INPUT, email)
        self.fill(self.MESSAGE_TEXTAREA, message)
    
    def click_send_button(self) -> None:
        self.click(self.SEND_BUTTON)
    
    def submit_contact_form(self, name: str, email: str, message: str) -> None:
        self.fill_contact_form(name, email, message)
        self.click_send_button()

