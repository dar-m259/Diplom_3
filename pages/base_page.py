import allure

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

TIMEOUT = 10

class BasePage:
    
    def __init__(self, driver):
        self.driver = driver

    @property
    def url(self) -> str:
        return self.driver.current_url

    @allure.step("Ожидание элемента {locator}")
    def wait_for_element(self, locator, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
    
    @allure.step("Ожидание исчезновения элемента {locator}")
    def wait_for_element_to_disappear(self, locator, timeout=60):
        return WebDriverWait(self.driver, timeout).until(EC.invisibility_of_element_located(locator))
    
    @allure.step("Кликнуть по элементу {locator}")
    def click_element(self, locator):
        element = self.wait_for_element(locator)
        element.click()

    @allure.step("Кликнуть по элементу {locator}")
    def click_element_js(self, locator):
        element = self.wait_for_element(locator)
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Скролл до элемента {locator}")
    def scroll_to_element(self, locator):
        element = self.wait_for_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step("Перетащить элемент {source_locator} на элемент {target_locator}")
    def drag_and_drop(self, source_locator, target_locator, timeout=10):
        wait = WebDriverWait(self.driver, timeout)
        
        source = wait.until(EC.presence_of_element_located(source_locator))
        target = wait.until(EC.presence_of_element_located(target_locator))
        
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", source)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", target)
        
        import time
        time.sleep(0.5)
        
        return self._drag_and_drop_js(source, target)
    
    def _drag_and_drop_js(self, source, target):
        js_code = """
        function simulateDragAndDrop(source, target) {
            if (!source || !target) {
                console.error('Элементы не найдены');
                return false;
            }
            
            var sourceRect = source.getBoundingClientRect();
            var targetRect = target.getBoundingClientRect();
            
            var sourceX = sourceRect.left + sourceRect.width / 2;
            var sourceY = sourceRect.top + sourceRect.height / 2;
            var targetX = targetRect.left + targetRect.width / 2;
            var targetY = targetRect.top + targetRect.height / 2;
            
            var dataTransfer = new DataTransfer();
            
            // 1. Drag Start
            var dragStartEvent = new DragEvent('dragstart', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            });
            source.dispatchEvent(dragStartEvent);
            
            // 2. Drag Over
            for (var i = 0; i < 3; i++) {
                var dragOverEvent = new DragEvent('dragover', {
                    bubbles: true,
                    cancelable: true,
                    dataTransfer: dataTransfer,
                    clientX: targetX,
                    clientY: targetY
                });
                target.dispatchEvent(dragOverEvent);
            }
            
            // 3. Drop
            var dropEvent = new DragEvent('drop', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer,
                clientX: targetX,
                clientY: targetY
            });
            target.dispatchEvent(dropEvent);
            
            // 4. Drag End
            var dragEndEvent = new DragEvent('dragend', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            });
            source.dispatchEvent(dragEndEvent);
            
            return true;
        }
        
        return simulateDragAndDrop(arguments[0], arguments[1]);
        """
        
        return self.driver.execute_script(js_code, source, target) 

    @allure.step("Элемент {locator} отображается")
    def element_is_displayed(self, locator):
        try:
            element = self.driver.find_element(*locator)
            return element.is_displayed()
        except:
            return False
        
    @allure.step("Получить текст элемента {locator}")
    def get_text_from_element(self, locator):
        element = self.wait_for_element(locator)
        return element.text

    @allure.step("Ввести текст в поле {locator}")
    def send_keys_to_element(self, locator, keys):
        element = self.wait_for_element(locator)
        element.clear()
        element.send_keys(keys)
    