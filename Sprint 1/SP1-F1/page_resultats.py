import time
from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from page_accueil  import PageAccueil
from utils.assert_keywords import placeholder_should_be, message_should_be


# --- Setup global du driver ---
def setup() -> WebDriver:
    driver = webdriver.Chrome()
    driver.get("https://www.doctolib.fr/")
    driver.maximize_window()
    driver.implicitly_wait(5)
    return driver

# --- Page de résultats ---
class PageResultats:
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

# --- TEST 1 : Vérification des placeholders ---
def test_placeholder_verification():
        driver = setup()
        page_accueil = PageAccueil(driver)

        # Vérification des placeholders
        placeholder_should_be(page_accueil.input_speciality(), "Nom, spécialité, établissement,...")
        placeholder_should_be(page_accueil.input_location(), "Où ?")

        driver.quit()

# --- TEST 2 : CT-RES-01 – Vérifier la fonctionnalité de recherche ---
def test_ct_res_01():
        driver = setup()
        page_accueil = PageAccueil(driver)

        # Gestion du pop-up cookies (si présent)
        page_accueil.click_cookies()
        # Remplir le champ specialité
        page_accueil.fill_search_form_speciality("dentist")
        # Gestion des suggestions
        page_accueil.click_default_speciality()
        # Remplir le champ localisation
        page_accueil.fill_search_form_location("paris")
        # Gestion des suggestions
        page_accueil.click_default_localisation()
        # Cliquer sur "Rechercher"
        page_accueil.click_search()
        # Pause pour vérifier manuellement le résultat ou laisser charger la page
        time.sleep(3)

        driver.quit()


# --- TEST 3 : CT-RES-02 – Vérifier le message “aucun résultat trouvé” ---
def test_ct_res_02():
        driver = setup()
        page_accueil = PageAccueil(driver)

        # Gestion du pop-up cookies (si présent)
        page_accueil.click_cookies()
        # Remplir le champ specialité
        page_accueil.fill_search_form_speciality("Pied gauche")
        # Remplir le champ localisation
        page_accueil.fill_search_form_location("Tunis")
        # Gestion des suggestions
        page_accueil.click_default_localisation()
        # Cliquer sur "Rechercher"
        page_accueil.click_search()
        # Vérification des messages
        message_should_be(page_accueil.output_message(), "Nous n'avons trouvé aucun résultat pour votre recherche")
        # Pause pour vérifier manuellement le résultat ou laisser charger la page
        time.sleep(6)

        driver.quit()