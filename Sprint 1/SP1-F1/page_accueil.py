from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.remote.webdriver import WebDriver

class PageAccueil:

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)
        self.main_handle = self.driver.current_window_handle

    def go_to(self):
        self.driver.get("https://www.doctolib.fr/")
        self.driver.maximize_window()
        # --- Éléments ---
    def input_speciality(self):
        return self.driver.find_element(By.XPATH, "/html/body/div[2]/div/main/div[1]/div/div/section/div[2]/div/form/div[1]/div/div/input")

    def input_location(self):
        return self.driver.find_element(By.XPATH, "/html/body/div[2]/div/main/div[1]/div/div/section/div[2]/div/form/div[2]/div/div/div/input")

    def search_button(self):
        return self.driver.find_element(By.XPATH, "/html/body/div[2]/div/main/div[1]/div/div/section/div[2]/div/form/div[2]/button")

    def cookies_button(self):
        return self.driver.find_element(By.ID,"didomi-notice-disagree-button")

    def input_default_localisation(self):
        return self.driver.find_element(By.XPATH, "/html/body/div[2]/div/main/div[1]/div/div/section/div[2]/div/form/div[2]/div/div/div[2]/ul/li[2]/button")

    def input_default_speciality(self):
        return self.driver.find_element(By.XPATH, "/html/body/div[2]/div/main/div[1]/div/div/section/div[2]/div/form/div[1]/div/div[2]/ul/li[1]/button")

    def output_message(self):
        return self.driver.find_element(By.XPATH,"/html/body/div[2]/div/main/div[1]/div[2]/div[3]/div/div[1]/div/div/div/div/div[1]/div")


    def click_search(self):
            self.search_button().click()
        # --- Actions ---
    def fill_search_form_speciality(self, speciality):
            self.input_speciality().clear()
            self.input_speciality().send_keys(speciality)
            pass

    def fill_search_form_location(self, location):
            self.input_location().clear()
            self.input_location().send_keys(location)
            pass

    def click_cookies(self):
            self.cookies_button().click()

    def click_default_speciality(self):
           self.input_default_speciality().click()

    def click_default_localisation(self):
           self.input_default_localisation().click()