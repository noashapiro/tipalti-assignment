from playwright.sync_api import Page, expect


class BasePage:
    
    def __init__(self, page: Page):
        self.page = page
    
    def navigate_to(self, url: str) -> None:
        self.page.goto(url)
    
    def click(self, locator: str) -> None:
        self.page.locator(locator).click()
    
    def fill(self, locator: str, text: str) -> None:
        self.page.locator(locator).fill(text)
    
    def get_text(self, locator: str) -> str:
        return self.page.locator(locator).text_content()
    
    def get_all_text_contents(self, locator: str) -> list[str]:
        return self.page.locator(locator).all_text_contents()
    
    def is_visible(self, locator: str) -> bool:
        return self.page.locator(locator).is_visible()
    
    def wait_for_selector(self, locator: str, timeout: int = 5000) -> None:
        self.page.wait_for_selector(locator, timeout=timeout)

