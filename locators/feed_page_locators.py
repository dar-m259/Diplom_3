from selenium.webdriver.common.by import By

class FeedPageLocators:
    
    CONSTRUCTOR_LINK = (By.XPATH, ".//p[text()='Конструктор']/parent::a") #Гиперссылка "Конструктор"
    ORDER_FEED_LINK = (By.XPATH, ".//p[text()='Лента Заказов']/parent::a") #Гиперссылка "Лента Заказов"

    FEED_HEADER = (By.XPATH, ".//h1[text()='Лента заказов']") #Заголовок "Лента заказов"

    ALL_TIME_COUNTER = (By.XPATH, ".//p[text()='Выполнено за все время:']/following-sibling::p") #Счетчик "Выполнено за всё время"
    FIN_TODAY_COUNTER = (By.XPATH, ".//p[text()='Выполнено за сегодня:']/following-sibling::p") #Счетчик "Выполнено за сегодня"

    ORDERS_READY = (By.XPATH, ".//ul[@class='OrderFeed_orderListReady__1YFem OrderFeed_orderList__cBvyi']/li[text()='Все текущие заказы готовы!']") #Надпись "Все текущие заказы готовы!"
    ORDER_NUMBER = (By.XPATH, ".//ul[@class='OrderFeed_orderListReady__1YFem OrderFeed_orderList__cBvyi']/li") #Номер заказа в работе
    