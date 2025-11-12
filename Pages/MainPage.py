import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class MainPage:
    def __init__(self, driver, url):
        self.driver = driver
        self.driver.get(url)
        self.driver.maximize_window()
        self.close_communication_if_exists()

    @allure.title('UI. Расширенный поиск по названию фильма')
    def search_by_name(self):

        with allure.step('Кликнуть на кнопку расширенного поиска'):
            self._exp_search_but = self.driver.find_element(By.XPATH, "//a[@aria-label='Расширенный поиск']").click()

        with allure.step('Ввести в поле "Искать фильм:" название фильма'):
            self._find_film = self.driver.find_element(By.ID, 'find_film').send_keys('John Wick')

        with allure.step('Кликнуть кнопку поиска'):
            self._wait_but = WebDriverWait(self.driver, 20).until(
                EC.element_to_be_clickable((By.XPATH, "//input[@class='el_18 submit nice_button']")))
            self._click_but = self.driver.find_element(By.XPATH, "//input[@class='el_18 submit nice_button']").click()

        self._search_by_name_result = (self.driver.find_element
                                       (By.CLASS_NAME, 'search_results_topText').text.strip().replace
                                       ('поиск: John Wick • результаты: ', ''))
        print(self._search_by_name_result)
        return int(self._search_by_name_result)

    @allure.title('UI. Расширенный поиск по году выхода фильма')
    def search_by_year(self):

        with allure.step('Кликнуть на кнопку расширенного поиска'):
            self._exp_search_but = self.driver.find_element(By.XPATH, "//a[@aria-label='Расширенный поиск']").click()

        with allure.step('Ввести в поле "+ год:" год выхода фильма'):
            self._find_film_by_year = self.driver.find_element(By.ID, 'year').send_keys('2025')

        with allure.step('Кликнуть кнопку поиска'):
            self._wait_but = WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(
                (By.XPATH, "//input[@class='el_18 submit nice_button']")))
            self._click_but = self.driver.find_element(By.XPATH, "//input[@class='el_18 submit nice_button']").click()

        self._search_by_year_result = (self.driver.find_element
                                       (By.CLASS_NAME, 'search_results_topText').text.strip().replace
                                       ('поиск: • результаты: ', ''))
        print(self._search_by_year_result)
        return int(self._search_by_year_result)

    @allure.title('UI. Расширенный поиск по стране')
    def search_by_country(self):

        with allure.step('Кликнуть на кнопку расширенного поиска'):
            self.driver.find_element(By.XPATH, "//a[@aria-label='Расширенный поиск']").click()

        with allure.step('Выбрать страну в выпадающем списке "+ страна:"'):
            self.driver.find_element(By.ID, 'country').click()
            self.driver.find_element(
                By.XPATH, '//*[@id="country"]/option[43]').click()

        with allure.step('Кликнуть кнопку поиска'):
            self._wait_but = WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(
                (By.XPATH, "//input[@class='el_18 submit nice_button']")))
            self._click_but = self.driver.find_element(By.XPATH, "//input[@class='el_18 submit nice_button']").click()

        self._search_by_country_result = self.driver.find_element(By.XPATH,
            '//*[@id="block_left_padtop"]/div/table/tbody/tr/td/table/tbody/tr[1]/td/table/tbody/tr[1]/td/h1/font').text
        print(self._search_by_country_result)
        return str(self._search_by_country_result)

    @allure.title('UI. Расширенный поиск по жанру фильма')
    def search_by_genre(self):

        with allure.step('Кликнуть на кнопку расширенного поиска'):
            self._exp_search_but = self.driver.find_element(By.XPATH, "//a[@aria-label='Расширенный поиск']").click()

        with allure.step('Выбрать жанр в поле выбора жанра'):
            self._find_film_by_genre = self.driver.find_element(By.XPATH, '//*[@id="m_act[genre]"]/option[7]').click()

        with allure.step('Кликнуть кнопку поиска'):
            self._wait_but = WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(
                (By.XPATH, "//input[@class='el_18 submit nice_button']")))
            self._click_but = self.driver.find_element(By.XPATH, "//input[@class='el_18 submit nice_button']").click()

        self._search_by_genre_result = (self.driver.find_element
                                       (By.CLASS_NAME, 'search_results_topText').text.strip().replace
                                       ('поиск: • результаты: ', ''))
        print(self._search_by_genre_result)
        return int(self._search_by_genre_result)

    @allure.title('UI. Расширенный поиск по прокатчику')
    def search_by_rental_company(self):

        with allure.step('Кликнуть на кнопку расширенного поиска'):
            self._exp_search_but = self.driver.find_element(By.XPATH, "//a[@aria-label='Расширенный поиск']").click()

        with allure.step('Выбрать прокатчика в выпадающем списке "+ прокатчик:"'):
            self._rental_company = self.driver.find_element(By.XPATH, '//*[@id="company"]/option[62]').click()

        with allure.step('Кликнуть кнопку поиска'):
            self._wait_but = WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(
                (By.XPATH, "//input[@class='el_18 submit nice_button']")))
            self._click_but = self.driver.find_element(By.XPATH, "//input[@class='el_18 submit nice_button']").click()

        self._search_by_rental_company = (self.driver.find_element
                                       (By.CLASS_NAME, 'search_results_topText').text.strip().replace
                                       ('поиск: • результаты: ', ''))
        print(self._search_by_rental_company)
        return int(self._search_by_rental_company)

    def close_communication_if_exists(self, timeout=10):
        element = WebDriverWait(
            self.driver,
            timeout).until(
            EC.any_of(
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR,
                     '[aria-label="Закрыть коммуникацию"]')),
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR,
                     '[name="kp_query"]'))))
        if element.get_attribute("aria-label") == "Закрыть коммуникацию":
            element.click()
