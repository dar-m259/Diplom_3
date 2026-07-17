from selenium.webdriver.common.by import By

class LoginPageLocators:
    
    EMAIL_FIELD = (By.XPATH, ".//label[text()='Email']/following-sibling::input") #Поле ввода "Email"
    PASSWORD_FIELD = (By.XPATH, ".//label[text()='Пароль']/following-sibling::input") #Поле ввода "Пароль"
    LOG_BUTTON = (By.CSS_SELECTOR, ".button_button_size_medium__3zxIa") #Кнопка "Войти"
    