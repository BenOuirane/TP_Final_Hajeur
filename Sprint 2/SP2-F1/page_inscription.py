from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.remote.webdriver import WebDriver

class PageIns:

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)
        self.main_handle = self.driver.current_window_handle

    def go_to(self):
        self.driver.get("https://www.doctolib.fr/sessions/new/username_sign_up?context=navigation_bar")
        self.driver.maximize_window()

      # --- Éléments ---
    def input_email_tel(self):
        return self.driver.find_element(By.XPATH, "/html/body/div[2]/div/main/div[1]/div/div/div/div/div/div/form/div[2]/div/div/div/div/div/span[1]/input")

    def continuer_button(self):
        return self.driver.find_element(By.XPATH, "/html/body/div[2]/div/main/div[1]/div/div/div/div/div/div/form/div[3]/button/span")

    def error_button(self):
        return self.driver.find_element(By.ID, "error-message")

    def cookies_button(self):
        return self.driver.find_element(By.ID, "didomi-notice-disagree-button")


    def click_continue(self):
            self.continuer_button().click()

    def click_cookies(self):
            self.cookies_button().click()

        # --- Actions ---
    def fill_insc_form_email_tel(self, email_tel):
            self.input_email_tel().clear()
            self.input_email_tel().send_keys(email_tel)
            pass
