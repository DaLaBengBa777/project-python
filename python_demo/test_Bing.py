import time

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_bing_search(selenium):
    print("正在打开 Bing...")
    selenium.get("https://www.bing.com")

    wait = WebDriverWait(selenium, 10)

    # Bing 搜索框 id 是 sb_form_q
    el = wait.until(EC.element_to_be_clickable((By.ID, "sb_form_q")))
    print("搜索框输入位置", el)

    el.send_keys("hello world")
    el.send_keys(Keys.ENTER)

    # 等标题变成结果页标题，再断言
    wait.until(EC.title_contains("hello world"))
    print(f"当前网页标题是: {selenium.title}")
    
    assert "hello world" in selenium.title

    #pytest test_Bing.py --driver edge --html=report.html
    
    