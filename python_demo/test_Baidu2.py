import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_baidu_search(selenium):
    print("正在打开百度...")
    selenium.get("https://www.baidu.com")

    wait = WebDriverWait(selenium, 10)
    kw = wait.until(EC.presence_of_element_located((By.ID, "kw")))

    # 核心：用 JS 直接设置值并触发事件，绕过焦点拦截
    selenium.execute_script(
        """
        const el = arguments[0];
        el.value = arguments[1];
        el.dispatchEvent(new Event('input', { bubbles: true }));
        el.dispatchEvent(new Event('change', { bubbles: true }));
        """,
        kw,
        "hello word",
    )
    print("已通过 JS 注入文本")

    # 用 JS 直接点击搜索按钮（或模拟回车），同样绕开交互限制
    selenium.execute_script("arguments[0].form.submit();", kw)

    wait.until(EC.title_contains("hello word"))
    print(f"当前网页标题是: {selenium.title}")
    assert "hello word" in selenium.title

    #pytest test_Baidu2.py --driver chrome --html=report.html
