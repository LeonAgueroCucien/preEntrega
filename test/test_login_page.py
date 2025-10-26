import pytest
from page.login_page import LoginPage
from data.data_login import CASOS_LOGIN

def test_login(driver):
    #crear objeto e instanciarlo
    loginPage = LoginPage(driver)
    loginPage.open()
    loginPage.login()
    

