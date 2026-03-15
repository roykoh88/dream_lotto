import tempfile
import textwrap
import shutil
import time
import uuid
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def user_info():
    #사용자 입력
    gender = input('성별을 입력하세요(남성/여성)').strip() or '남성'
    calendar = input('달력을 선택하세요 (양력/음력(평)/음력(윤))').strip() or '양력'
    year = input('출생년도를 입력하세요(예: 1988)').strip() or '1988'
    month = input('출생월을 입력하세요(예: 10)').strip() or '10'
    day = input('출생일을 입력하세요(예: 20)').strip() or '20'
    return gender, calendar, year, month, day

def get_naver_fortune_full(gender, calendar, year, month, day, headless=False):
    driver = None
    profile_dir = None
    try:
        options = Options()
        # if headless:
        options.add_argument("--headless")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        
        # 여기서 임시 사용자 데이터 디렉토리 생성
        profile_dir = f"/tmp/selenium_profile_{uuid.uuid4()}"
        os.makedirs(profile_dir, exist_ok=True)
        options.add_argument(f"--user-data-dir={profile_dir}")
        driver = webdriver.Chrome(options=options)
        driver.get("https://m.search.naver.com/search.naver?sm=mtp_hty.top&where=m&query=오늘의%20운세")

        wait = WebDriverWait(driver, 10)

        # 1. 성별 선택
        gender_value = {"남성": "m", "여성": "f", "남": "m", "여": "f"}.get(gender, "m")
        gender_select = wait.until(EC.presence_of_element_located((By.NAME, "u1")))
        gender_select.find_element(By.CSS_SELECTOR, f"option[value='{gender_value}']").click()

        # 2. 양력/음력 선택
        calendar_map = {
            "양력": "solar",
            "음력(평)": "lunarGeneral",
            "음력(윤)": "lunarLeap",
            "양": "solar",
            "평": "lunarGeneral",
            "윤": "lunarLeap"
        }
        calendar_value = calendar_map.get(calendar, "solar")
        calendar_select = driver.find_element(By.NAME, "u3")
        calendar_select.find_element(By.CSS_SELECTOR, f"option[value='{calendar_value}']").click()

        time.sleep(0.5)

        # 3. 생년월일 드롭다운 열기
        date_trigger = driver.find_element(By.CSS_SELECTOR, ".pop_select_box._dateCustomSelect .select_pop._trigger")
        date_trigger.click()
        time.sleep(1)

        # 4. 년 선택
        years = driver.find_elements(By.CSS_SELECTOR, "div.select_box._root div.group_select:nth-of-type(1) li")
        for y in years:
            if y.get_attribute("data-value") == year:
                y.click()
                break
        time.sleep(0.5)

        # 5. 월 선택
        months = driver.find_elements(By.CSS_SELECTOR, "div.select_box._root div.group_select:nth-of-type(2) li")
        for m in months:
            if m.get_attribute("data-value") == str(int(month)):
                m.click()
                break
        time.sleep(0.5)

        # 6. 일 선택
        days = driver.find_elements(By.CSS_SELECTOR, "div.select_box._root div.group_select:nth-of-type(3) li")
        for d in days:
            if d.get_attribute("data-value") == str(int(day)):
                d.click()
                break
        time.sleep(0.5)

        # 7. 운세 확인하기 버튼 클릭
        check_btn = driver.find_element(By.CSS_SELECTOR, ".result_btn a._resultBtn")
        check_btn.click()

        # 8. 결과 로딩 대기 및 추출
        result_box = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div.hidden_box")))

        summary = result_box.find_element(By.CSS_SELECTOR, "span.summary").text
        date = result_box.find_element(By.CSS_SELECTOR, "span.date").text
        detail = result_box.find_element(By.CSS_SELECTOR, "p.text").text

        driver.quit()

        return {
            "오늘 날짜": date,
            "총운평": summary,
            "Lucky": detail
        }

    except Exception as e:
        print("오류 발생:", e)
        # driver.quit()
        return None 
    
    finally:
        if driver is not None:
            driver.quit()
            print('드라이브 종료')
        # 필요하면 임시 폴더 삭제 추가 가능
    

# if __name__ == '__main__':
#     print('MAIN code')
#     result = None
        
#     try :
#         gender, calendar, year, month, day =  user_info()
#         result = get_naver_fortune_full(
#             gender=gender, calendar=calendar, year=year, month=month, day=day, headless=True)
#     except Exception as e:
#         print("오류 발생:", e)
#         result = None


    # import textwrap

    # max_width = 80  # 한 줄 최대 글자수

    # for key, value in result.items():
    #     wrapped_text = textwrap.fill(value, width=max_width)
    #     print(f"{key}: {wrapped_text}\n")
print('실행')