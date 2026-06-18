from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)  # Batas waktu tunggu maksimal 10 detik

    def find_element(self, locator):
        """Menunggu elemen muncul di layar sebelum mengambilnya"""
        return self.wait.until(EC.presence_of_element_located(locator))

    def click_element(self, locator):
        """Menunggu elemen dapat diklik, lalu mengekliknya"""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def input_text(self, locator, text):
        """Menunggu elemen input muncul, membersihkannya, lalu mengetik teks"""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        """Mengambil teks dari suatu elemen web"""
        return self.find_element(locator).text
    
    // test