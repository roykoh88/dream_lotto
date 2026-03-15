from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import traceback

def get_haemong_from_luluddream(dream_text):
    options = Options()
    options.add_argument("--headless")  # GUI 없이 실행
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=options)

    try:
        driver.get("https://www.luluddream.com/")

        wait = WebDriverWait(driver, 10)

        # 입력창 찾기
        input_box = wait.until(EC.presence_of_element_located(
            (By.XPATH, '//input[@placeholder="예: 돈이 쏟아지는 꿈은 뭘까?"]')
        ))
        input_box.clear()
        input_box.send_keys(dream_text)

        # 버튼 클릭
        search_btn = wait.until(EC.element_to_be_clickable(
            (By.XPATH, '//button[text()="AI 해석"]')
        ))
        search_btn.click()

        # 결과 추출
        result_div = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'p.whitespace-pre-wrap.text-gray-700.mb-18'))
        )
        return result_div.text

    except Exception as e:
        return f"에러 발생: {e}\n{traceback.format_exc()}"

    finally:
        driver.quit()
