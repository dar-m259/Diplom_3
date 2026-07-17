import allure

from locators.feed_page_locators import FeedPageLocators

class TestFeed:
    
    @allure.title("Счётчик «Выполнено за всё время» увеличивается при создании нового заказа")
    @allure.description("Проверяется, что при создании нового заказа счётчик «Выполнено за всё время» увеличивается")
    def test_after_creating_order_all_time_counter_updates(self, driver_authorized):
        driver_authorized.to_feed_page()

        all_time_counter_old = driver_authorized.get_text_from_element(FeedPageLocators.ALL_TIME_COUNTER)
        
        driver_authorized.to_main_page()
        driver_authorized.create_order()
        driver_authorized.to_feed_page()
        
        all_time_counter = driver_authorized.get_text_from_element(FeedPageLocators.ALL_TIME_COUNTER)
        
        assert int(all_time_counter) == int(all_time_counter_old) + 1 

    @allure.title("Счётчик «Выполнено за сегодня» увеличивается при создании нового заказа")
    @allure.description("Проверяется, что при создании нового заказа счётчик «Выполнено за сегодня» увеличивается")
    def test_after_creating_order_finished_today_counter_updates(self, driver_authorized):
        driver_authorized.to_feed_page()
        driver_authorized.scroll_to_element(FeedPageLocators.FIN_TODAY_COUNTER)
        
        today_counter_old = driver_authorized.get_text_from_element(FeedPageLocators.FIN_TODAY_COUNTER)
        
        driver_authorized.to_main_page()
        driver_authorized.create_order()
        driver_authorized.to_feed_page()
        
        today_counter = driver_authorized.get_text_from_element(FeedPageLocators.FIN_TODAY_COUNTER)
        
        assert int(today_counter) == int(today_counter_old) + 1

    @allure.title("Номер нового созданного заказа отображается в разделе «В работе»")
    @allure.description("Проверяется, что после оформления заказа его номер отображается в разделе «В работе»")
    def test_created_order_displayed_in_progress_column(self, driver_authorized):
        order_number = f'0{driver_authorized.create_order_and_get_number()}'
        
        driver_authorized.to_feed_page()

        driver_authorized.wait_for_element_to_disappear(FeedPageLocators.ORDERS_READY)        

        assert driver_authorized.get_text_from_element(FeedPageLocators.ORDER_NUMBER) == order_number


