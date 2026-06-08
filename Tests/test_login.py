import pytest
import csv
from Pages.login_page import LoginPage

# --- FUNGSI UNTUK MEMBACA DATA CSV ---
def load_data_from_csv(file_path):
    data = []
    with open(file_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            data.append((row['username'], row['password'], row['scenario']))
    return data

# Load data dari folder data/user_data.csv
test_data = load_data_from_csv("Data/user_data.csv")

@pytest.mark.parametrize("username, password, scenario", test_data)
def test_login_saucedemo(driver, username, password, scenario):
    # 1. Inisialisasi halaman login
    login_page = LoginPage(driver)
    
    # 2. Buka website SauceDemo
    login_page.open_page()
    
    # 3. Lakukan aksi login menggunakan data dari CSV
    login_page.login(username, password)
    
    # 4. Validasi hasil (Assertion) berdasarkan skenario
    if scenario == "valid":
        assert "inventory.html" in driver.current_url
    elif scenario == "locked":
        assert "Sorry, this user has been locked out" in login_page.get_error_text()
    elif scenario == "invalid_user" or scenario == "wrong_pass":
        assert "Username and password do not match" in login_page.get_error_text()