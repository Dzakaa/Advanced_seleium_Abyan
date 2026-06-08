from selenium.webdriver.common.by import By
from .base_page import BasePage

class LoginPage(BasePage):
    # Definisi ID / Elemen-elemen di halaman Login (Locators)
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://www.saucedemo.com/"

    def open_page(self):
        """Membuka tautan halaman login"""
        self.driver.get(self.url)

    def login(self, username, password):
        """Aksi proses pengisian form hingga klik login"""
        self.input_text(self.USERNAME_INPUT, username)
        self.input_text(self.PASSWORD_INPUT, password)
        self.click_element(self.LOGIN_BUTTON)

    def get_error_text(self):
        """Mengambil pesan error jika login gagal"""
        return self.get_text(self.ERROR_MESSAGE)