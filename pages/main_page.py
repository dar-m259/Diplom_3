import allure

from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from locators.feed_page_locators import FeedPageLocators

class MainPage(BasePage):
    
    @allure.step("Кликнуть по гиперссылке 'Конструктор'")
    def to_main_page(self):
        self.click_element(MainPageLocators.CONSTRUCTOR_LINK)
        self.wait_for_element(MainPageLocators.CONSTRUCTOR)

        return self.url

    @allure.step("Кликнуть по гиперссылке 'Лента Заказов'")
    def to_feed_page(self):
        self.click_element_js(MainPageLocators.ORDER_FEED_LINK)
        self.wait_for_element(FeedPageLocators.FEED_HEADER)

        return self.url
    
    @allure.step("Кликнуть по ингредиенту")
    def click_on_ingredient(self, locator):
        self.scroll_to_element(locator)

        return self.click_element(locator)

    @allure.step("Отображается окно с деталями")    
    def info_is_displayed(self):
        return self.element_is_displayed(MainPageLocators.DETAILS)
    
    @allure.step("Кликнуть по иконке крестика")
    def close_info(self):
        self.click_element(MainPageLocators.CLOSE_ICON)
        self.wait_for_element_to_disappear(MainPageLocators.DETAILS)

    @allure.step("Добавить булку в корзину")
    def add_bun_to_basket(self):
        return self.drag_and_drop(MainPageLocators.BUN, MainPageLocators.BASKET_LIST)
    
    @allure.step("Добавить ингредиент в корзину")
    def add_ingredient_to_basket(self):
        return self.drag_and_drop(MainPageLocators.SAUCE, MainPageLocators.BASKET_LIST)
    
    @allure.step("Получить значение счётчика для булки")
    def bun_counter_number(self):
        return self.get_text_from_element(MainPageLocators.COUNTER_BUN)
    
    @allure.step("Получить значение счётчика для ингредиента")
    def ingredient_counter_number(self):
        return self.get_text_from_element(MainPageLocators.COUNTER_SAUCE)
    
    @allure.step("Оформить заказ")
    def create_order(self):
        self.drag_and_drop(MainPageLocators.BUN, MainPageLocators.BASKET_LIST)
        self.drag_and_drop(MainPageLocators.SAUCE, MainPageLocators.BASKET_LIST)
        self.drag_and_drop(MainPageLocators.FILLING, MainPageLocators.BASKET_LIST)
        self.click_element(MainPageLocators.ORDER_BUTTON)
        self.wait_for_element_to_disappear(MainPageLocators.NUMBER_OVERLAY)
        self.click_element_js(MainPageLocators.CLOSE_ICON_2)

    @allure.step("Оформить заказ и получить его номер")
    def create_order_and_get_number(self):
        self.drag_and_drop(MainPageLocators.BUN, MainPageLocators.BASKET_LIST)
        self.drag_and_drop(MainPageLocators.SAUCE, MainPageLocators.BASKET_LIST)
        self.drag_and_drop(MainPageLocators.FILLING, MainPageLocators.BASKET_LIST)
        self.click_element(MainPageLocators.ORDER_BUTTON)
        self.wait_for_element_to_disappear(MainPageLocators.NUMBER_OVERLAY)

        order_number = self.get_text_from_element(MainPageLocators.ORDER_NUMBER)

        self.click_element_js(MainPageLocators.CLOSE_ICON_2)
        
        return order_number

    