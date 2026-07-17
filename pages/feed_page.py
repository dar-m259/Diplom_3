import allure

from pages.base_page import BasePage
from locators.feed_page_locators import FeedPageLocators
from locators.main_page_locators import MainPageLocators

class FeedPage(BasePage):
    
    @allure.step("Кликнуть на гиперссылку 'Конструктор'")
    def to_main_page(self):
        self.click_element(FeedPageLocators.CONSTRUCTOR_LINK)
        self.wait_for_element(MainPageLocators.CONSTRUCTOR)

        return self.url
    
    @allure.step("Кликнуть на гиперссылку 'Лента Заказов'")
    def to_feed_page(self):
        self.click_element_js(MainPageLocators.ORDER_FEED_LINK)
        self.wait_for_element(FeedPageLocators.FEED_HEADER)

        return self.url    
