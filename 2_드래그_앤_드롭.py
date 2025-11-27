from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
import time  # 시간 관련 함수를 사용하기 위해 time 모듈을 임포트


# 옵션 설정을 위해 option 객체 생성
options = webdriver.ChromeOptions()

options.add_experimental_option("detach", True)
options.add_argument("disable-blink-features=AutomationControlled")  # 자동화 탐지 방지
options.add_experimental_option("excludeSwitches", ["enable-automation"])  # 자동화 표시 제거
options.add_experimental_option('useAutomationExtension', False)  # 자동화 확장 기능 사용 안 함

# 옵션을 적용하여 드라이버 객체 생성
driver = webdriver.Chrome(options=options)

driver.get("http://www.google.com")


source = driver.find_element(By.PARTIAL_LINK_TEXT, "이미지")
target = driver.find_element(By.CLASS_NAME, "gLFyf")

# 드래그 앤 드롭 실행
actions = ActionChains(driver)
actions.drag_and_drop(source, target).perform()

# Enter 키 사용하기
target.send_keys(Keys.ENTER)