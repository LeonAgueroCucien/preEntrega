from selenium import webdriver
from selenium.webdriver .common.by import By
from time import sleep

driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com")
sleep(1)

with open('username.txt', 'r') as user:
    user_target = user.readlines()

with open('password.txt', 'r') as password:
    user_password = password.readlines()

def login_atempt(user_field, password_field):
    try:
        username = driver.find_element(By. ID, "user-name")
        password_n = driver.find_element(By. ID, "password")
        login_button = driver.find_element(By. ID, "login-button")

        for u in user_field:
            for p in password_field:
                
                username.clear()
                password.clear()
                sleep(1)
                username.send_keys(u)
                print(f'User atempt -> {u}')
                password_n.send_keys(p)
                print(f'password atempt -> {p}')
                sleep(1)
                login_button.click()
                sleep(1)

                if 'inventory.html' is driver.current_url:
                    print(f'Login exitoso con:\nusername ->{u}\npassword->{p}')
                    

    except Exception as e:
        print(f'Error de login -> {e}')



login_atempt(user_target, user_password)