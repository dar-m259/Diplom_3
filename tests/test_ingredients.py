import allure
import pytest

from pages.main_page import MainPage
from locators.main_page_locators import MainPageLocators

class TestIngredients:
    
    @allure.title("При клике по ингредиенту появляется окно с деталями")
    @allure.description("Проверяется, что при клике по ингредиенту, появится всплывающее окно с деталями")
    @pytest.mark.parametrize('ingredient', [MainPageLocators.BUN, MainPageLocators.SAUCE, MainPageLocators.FILLING])
    def test_click_on_bun_and_ingredient_shows_info(self, driver_main_page, ingredient):
        main_page = MainPage(driver_main_page)
        
        main_page.click_on_ingredient(ingredient)

        assert main_page.info_is_displayed()

    @allure.title("Всплывающее окно с деталями закрывается кликом по крестику")
    @allure.description("Проверяется, что всплывающее окно с деталями закрывается кликом по крестику")
    def test_detail_info_closes(self, driver_main_page):
        main_page = MainPage(driver_main_page)
        
        main_page.click_on_ingredient(MainPageLocators.BUN)

        main_page.close_info()

        assert not main_page.info_is_displayed()

    @allure.title("Счётчик булки увеличивается при добавлении её в заказ")
    @allure.description("Проверяется, что при добавлении булки в заказ её счётчик увеличивается")
    def test_after_adding_bun_counter_changes(self, driver_main_page):
        main_page = MainPage(driver_main_page)
        
        main_page.add_bun_to_basket()
        
        assert main_page.bun_counter_number() == '2'

    @allure.title("Счётчик ингредиента увеличивается при добавлении его в заказ")
    @allure.description("Проверяется, что при добавлении ингредиента в заказ счётчик этого ингредиента увеличивается")
    def test_after_adding_ingredient_counter_changes(self, driver_main_page):
        main_page = MainPage(driver_main_page)

        main_page.add_ingredient_to_basket()

        assert main_page.ingredient_counter_number() == '1'




    



        
        
        

