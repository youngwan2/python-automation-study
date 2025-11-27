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

driver.get("http://www.naver.com")

time.sleep(2)

driver.execute_script("window.open(\"https://www.busanhopejournal.kr\")")

window_taps = driver.window_handles

driver.switch_to.window(window_taps[1])

time.sleep(5)

driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")

time.sleep(3)

driver.switch_to.window(window_taps[0])




