import pytest
import os
from selenium import webdriver

@pytest.fixture(scope="function")
def driver():
    options = webdriver.ChromeOptions()
    # --- TAMBAHAN UNTUK GITHUB ACTIONS ---
    options.add_argument("--headless=new") 
    options.add_argument("--window-size=1920,1080") 
    # -------------------------------------
    
    driver = webdriver.Chrome(options=options)
    
    yield driver
    
    driver.quit()

# --- FUNGSI SCREENSHOT OTOMATIS SAAT FAIL ---
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    
    # Jika test gagal pada saat dieksekusi (call)
    if report.when == 'call' and report.failed:
        driver = item.funcargs.get('driver')
        if driver:
            # Buat folder jika belum ada
            os.makedirs('reports/screenshots', exist_ok=True)
            # Bersihkan nama file agar tidak eror di Windows
            name = item.nodeid.replace('/', '_').replace('::', '_').replace(':', '_')
            driver.save_screenshot(f'reports/screenshots/{name}.png')
            print(f'\nScreenshot disimpan: {name}.png') 