import time
from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait
from page_inscription import PageIns
from utils.assert_keywords import  message_should_be


# --- Setup global du driver ---
def setup() -> WebDriver:
    driver = webdriver.Chrome()
    driver.get("https://www.doctolib.fr/sessions/new/username_sign_up?context=navigation_bar")
    driver.maximize_window()
    driver.implicitly_wait(5)
    return driver


class Inscription_Email_Tel:

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 3)
        self.main_handle = self.driver.current_window_handle


# --- TEST 1.1 : CT-INS-01 – Inscription – Saisie e-mail  ---
# --- Test avec  Email valide ---
def test_11_ct_ins_01():
        driver = setup()
        page_ins = PageIns(driver)
        # Gestion du pop-up cookies (si présent)
        page_ins.click_cookies()
        # Remplir le champ specialité
        page_ins.fill_insc_form_email_tel("hajer@gmail.com")
        # Continuer a l'etape suivante
        page_ins.click_continue()
        # Pause pour vérifier manuellement le résultat ou laisser charger la page
        time.sleep(5)

        driver.quit()

# --- TEST 1.2 : CT-INS-01 – Inscription – Saisie e-mail  ---
# --- Test avec  Email invalide ---
def test_12_ct_ins_01():
        driver = setup()
        page_ins = PageIns(driver)
        # Gestion du pop-up cookies (si présent)
        page_ins.click_cookies()
        # Remplir le champ specialité
        page_ins.fill_insc_form_email_tel("hajergmail.com")
        # Continuer a l'etape suivante
        page_ins.click_continue()
        # Vérification des messages
        message_should_be(page_ins.error_button(), "L'adresse e-mail ou le numéro de téléphone est incorrect")
        time.sleep(5)

        driver.quit()

# --- TEST 1.3 : CT-INS-01 – Inscription – Saisie téléphone ---
# --- Test avec  téléphone  valide ---
def test_13_ct_ins_01():
        driver = setup()
        page_ins = PageIns(driver)
        # Gestion du pop-up cookies (si présent)
        page_ins.click_cookies()
        # Remplir le champ specialité
        page_ins.fill_insc_form_email_tel("06 22 94 46 77")
        # Continuer a l'etape suivante
        page_ins.click_continue()
        # Pause pour vérifier manuellement le résultat ou laisser charger la page
        time.sleep(5)

        driver.quit()

# --- TEST 1.4 : CT-INS-01 – Inscription – Saisie  téléphone ---
# --- Test avec  téléphone  invalide ---
def test_14_ct_ins_01():
        driver = setup()
        page_ins = PageIns(driver)
        # Gestion du pop-up cookies (si présent)
        page_ins.click_cookies()
        # Remplir le champ specialité
        page_ins.fill_insc_form_email_tel("22 030 667")
        # Continuer a l'etape suivante
        page_ins.click_continue()
        # Pause pour vérifier manuellement le résultat ou laisser charger la page
        # Vérification des messages
        message_should_be(page_ins.error_button(), "L'adresse e-mail ou le numéro de téléphone est incorrect")
        time.sleep(5)

        driver.quit()