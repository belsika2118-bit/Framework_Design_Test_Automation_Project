
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from config.settings import BASE_URL

def before_scenario(context, scenario):
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")

    context.driver = webdriver.Chrome(options=options)
    context.driver.get(BASE_URL)

def after_scenario(context, scenario):
    context.driver.quit()
