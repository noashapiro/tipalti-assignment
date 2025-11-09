import pytest
from pages.home_page import HomePage


class TestDogMenu:
    
    def test_kika_menu_option(self, home_page: HomePage):
        dog_name = "Kika"
        
        home_page.open()
        home_page.click_menu_button()
        
        menu_items = home_page.get_menu_items()
        assert home_page.validate_menu_item_exists(dog_name, menu_items), \
            f"'{dog_name}' not found in menu items: {menu_items}"
        
        home_page.click_menu_item_by_text(dog_name)
        
        unique_message = f"hi {dog_name}."
        home_page.submit_contact_form(
            name="noa",
            email="abc@gmail.com",
            message=unique_message
        )
    
    def test_lychee_menu_option(self, home_page: HomePage):
        dog_name = "Lychee"
        
        home_page.open()
        home_page.click_menu_button()
        
        menu_items = home_page.get_menu_items()
        assert home_page.validate_menu_item_exists(dog_name, menu_items), \
            f"'{dog_name}' not found in menu items: {menu_items}"
        
        home_page.click_menu_item_by_text(dog_name)
        
        unique_message = f"how are you{dog_name}?"
        home_page.submit_contact_form(
            name="noa",
            email="abc@gmail.com",
            message=unique_message
        )
    
    def test_kimba_menu_option(self, home_page: HomePage):
        dog_name = "Kimba"
        
        home_page.open()
        home_page.click_menu_button()
        
        menu_items = home_page.get_menu_items()
        assert home_page.validate_menu_item_exists(dog_name, menu_items), \
            f"'{dog_name}' not found in menu items: {menu_items}"
        
        home_page.click_menu_item_by_text(dog_name)
        
        unique_message = f"nice to meet you {dog_name}"
        home_page.submit_contact_form(
            name="noa",
            email="abc@gmail.com",
            message=unique_message
        )

