from selenium.webdriver.common.by import By

class MainPageLocators:
    
    CONSTRUCTOR_LINK = (By.XPATH, ".//p[text()='Конструктор']/parent::a") #Гиперссылка "Конструктор"
    ORDER_FEED_LINK = (By.XPATH, ".//p[text()='Лента Заказов']/parent::a") #Гиперссылка "Лента Заказов"
    
    CONSTRUCTOR = (By.CLASS_NAME, "BurgerIngredients_ingredients__1N8v2") #Конструктор
    BUN = (By.XPATH, ".//p[text()='Краторная булка N-200i']/parent::a") #Опция булка "Краторная булка N-200i"
    COUNTER_BUN = (By.XPATH, ".//p[text()='Краторная булка N-200i']/parent::a/div[@class='counter_counter__ZNLkj counter_default__28sqi']/p") #Счетчик для булки "Краторная булка N-200i" 
    SAUCE = (By.XPATH, ".//p[text()='Соус Spicy-X']/parent::a") #Опция соус "Соус Spicy-X"
    COUNTER_SAUCE = (By.XPATH, ".//p[text()='Соус Spicy-X']/parent::a/div[@class='counter_counter__ZNLkj counter_default__28sqi']/p") #Счетчик для ингредиента "Соус Spicy-X"
    FILLING = (By.XPATH, ".//p[text()='Говяжий метеорит (отбивная)']/parent::a") #Опция начинка "Говяжий метеорит (отбивная)"
    
    DETAILS = (By.XPATH, ".//h2[text()='Детали ингредиента']") #Заголовок "Детали ингредиента"
    CLOSE_ICON = (By.CSS_SELECTOR, ".Modal_modal__close__TnseK") #Иконка крестик (в окне "Детали ингредиента")

    BASKET_LIST = (By.CLASS_NAME, "BurgerConstructor_basket__list__l9dp_") #Раздел корзины   
    ORDER_BUTTON = (By.CSS_SELECTOR, ".button_button_size_large__G21Vg") #Кнопка "Оформить заказ"

    ORDER_NUMBER = (By.XPATH, ".//section[@class='Modal_modal_opened__3ISw4 Modal_modal__P3_V5']//h2") #Номер заказа
    CLOSE_ICON_2 = (By.CSS_SELECTOR, ".Modal_modal__close__TnseK") #Иконка крестик (в окне "Ваш заказ начали готовить")

    NUMBER_OVERLAY = By.XPATH, ".//p[text()='идентификатор заказа']/preceding-sibling::h2[text()='9999']" #Плейсхолдер номера заказа
    