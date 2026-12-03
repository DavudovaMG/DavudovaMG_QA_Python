import allure
import pytest
from selenium import webdriver
from pages.login_page_shop import LoginPage
from pages.main_page_shop import MainPage
from pages.cart_page_shop import CartPage
from pages.order_placement_page_shop import OrderPlacementPage


@pytest.fixture(scope="session")
def driver():
    driver = webdriver.Firefox()
    driver.maximize_window()
    yield driver
    driver.quit()


@allure.feature("Авторизация")
@allure.severity("blocker")
@allure.title("Авторизация пользователя на сайте магазина")
@allure.description("Авторизация пользователя на сайте магазина")
def test_login(driver):
    with allure.step("Создаётся экземпляр класса LoginPage"):
        login_page = LoginPage(driver)
    with allure.step("Вызывается метод open() у объекта страницы"):
        login_page.open()
    with allure.step(
       "Выполняется вход: вызывается метод login_shop, которому передаются "
       "username: standard_user и password: secret_sauce"):
        login_page.login_shop("standard_user", "secret_sauce")


@allure.feature("Главная страница")
@allure.severity("blocker")
@allure.title("Добавление товаров в корзину")
@allure.description("Добавление в корзину ожидаемого списка товаров")
def test_main(driver):
    with allure.step("Создаётся экземпляр класса MainPage"):
        main_page = MainPage(driver)
    with allure.step("Выбор товаров"):
        main_page.main_shop("add-to-cart-sauce-labs-backpack")
        main_page.main_shop("add-to-cart-sauce-labs-bolt-t-shirt")
        main_page.main_shop("add-to-cart-sauce-labs-onesie")
    with allure.step("Просмотр корзины с товаром"):
        main_page.go_to_cart()


@allure.feature("Корзина")
@allure.severity("blocker")
@allure.title("Проверка содержимого корзины")
@allure.description(
    "Проверка содержимого корзины."
    "Выполняется сравнение содержимого корзимы с ожидаемым списком")
def test_cart(driver):
    with allure.step("Создаётся экземпляр класса CartPage"):
        cart_page = CartPage(driver)
    # Сюда кладём только то, что реально видно на странице
    with allure.step("Список ожидаемых в корзине названий товаров"):
        expected = [
            "Sauce Labs Bolt T-Shirt",
            "Sauce Labs Backpack",
            "Sauce Labs Onesie"
        ]
    with allure.step("Выполняется проверка содержимого"):
        cart_page.cart_content(expected)
    with allure.step("Переход к оформлению заказа"):
        cart_page.checkout()


@allure.feature("Оформление заказа")
@allure.severity("critical")
@allure.title("Оформление заказа")
@allure.description(
    "Оформление заказа и ввод ожидаемых значений."
    "Выполняется проверка, что итоговая сумма равна $58.29")
def test_order_placement(driver):
    with allure.step("Создаётся экземпляр класса OrderPlacementPage"):
        order_placement = OrderPlacementPage(driver)
    with allure.step("Ввод ожидаемых значений"):
        order_placement.fill_form("Мария", "Давудова", "445042")
    with allure.step(
         "Возвращённое значение присваивается переменной total_text"):
        total_text = order_placement.order_placement()
    # Закройте браузер
    driver.quit()
    # Проверьте, что итоговая сумма равна $58.29
    with allure.step(
         "В переменную expected записывается строка с ожидаемым результатом"):
        expected = "Total: $58.29"
    with allure.step(
         "Происходит проверка: сравнивается то, что реально получили"
         "(total_text), с тем, что ожидали (expected)"):
        assert total_text == expected, (
            f"Ожидалось '{expected}', но получено: '{total_text}'")
    print("Тест пройден: итоговая сумма верна.")
