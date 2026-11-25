import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# 1. 启动 Chrome 浏览器
# 注意：Selenium 4.6 以上版本会自动帮你下载和管理驱动，不需要手动下载 chromedriver

def test_baidu_search(selenium):  
    #可以不写webdriver.Chrome()和driver.quit()，只需要在方法参数中写selenium即可
    #driver = webdriver.()

    # 2. 打开百度网页
    print("正在打开百度...")
    selenium.get("https://www.baidu.com")


    #强制等待
    #time.sleep(2)

    #隐式等待
    #driver.implicitly_wait(2)

    #显式等待 可在函数中详细写明等待条件,例如等到XPATH的元素出现
    #wait=WebDriverWait(driver,2)
    #wait.until(EC.presence_of_element_located(By.XPATH,'//*[@id="chat-input-area"]'))
    
    # 获取元素并打印
    el=selenium.find_element(By.XPATH,'//*[@id="chat-textarea"]')
    print("搜索框输入位置",el)

    #搜索框输入
    time.sleep(1)
    el.send_keys("hello word")
    time.sleep(1)
    el.send_keys(Keys.ENTER)
    
    # 3. 打印网页标题，验证是否成功打开
    print(f"当前网页标题是: {selenium.title}")

    # 4. 断言：验证搜索是否成功
    assert "hello word" in selenium.title

    # 5. 关闭浏览器并释放资源
    # 如果你想让浏览器一直开着，可以注释掉下面这行
    #selenium.quit()

    #pytest --driver chrome --html=report.html
    # pytest --driver chrome --html=report.html