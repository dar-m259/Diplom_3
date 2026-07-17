import allure

from pages.main_page import MainPage
from pages.feed_page import FeedPage
from url import MAIN_URL, FEED_URL

class TestNavigation:
    
    @allure.title("Клик по гиперссылке «Конструктор» на главной странице")
    @allure.description("Проверяется, что при клике по гиперссылке «Конструктор» на главной странице адрес страницы остаётся прежним")
    def test_constructor_button_on_main_page_url_is_same(self, driver_main_page):
        main_page = MainPage(driver_main_page)
        
        current_url = main_page.to_main_page()

        assert current_url == MAIN_URL

    @allure.title("Клик по гиперссылке «Конструктор»")
    @allure.description("Проверяется, что при клике по гиперссылке «Конструктор» происходит переход на главную страницу контруктора")
    def test_constructor_button_leads_to_mainpage(self, driver_feed_page):
        feed_page = FeedPage(driver_feed_page)

        current_url = feed_page.to_main_page()

        assert current_url == MAIN_URL

    @allure.title("Клик по гиперссылке «Лента заказов» на странице заказов")
    @allure.description("Проверяется, что при клике по гиперссылке «Лента заказов» на странице заказов адрес страницы остаётся прежним")
    def test_feed_button_on_feed_page_url_is_same(self, driver_feed_page):
        feed_page = FeedPage(driver_feed_page)

        current_url = feed_page.to_feed_page()

        assert current_url == FEED_URL

    @allure.title("Клик по гиперссылке «Лента заказов»")
    @allure.description("Проверяется, что при клике по гиперссылке «Лента заказов» происходит переход на страницу заказов")
    def test_feed_button_leads_to_feed_page(self, driver_main_page):
        main_page = MainPage(driver_main_page)

        current_url = main_page.to_feed_page()

        assert current_url == FEED_URL
