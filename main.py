from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time
import random

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

total_responses = 2
url = 'https://docs.google.com/forms/d/e/1FAIpQLSdNE1FqAjklDGC8xQXKi2IdB8779KddEMuHWrxK1gIwZFSS4Q/viewform?usp=preview'

male_count = 0
female_count = 0
lgbt_count = 0
i = 0
for i in range(total_responses):

    #การเปิดฟอร์ม
    print(f"ฟอร์มชุดที่:  {i+1}")
    driver.get(url)
    time.sleep(2)

# -------------------------------------------------------------------------------------------------------

    #เพศ
    male_option_xpath = '//*[@id="i6"]/div[3]/div'
    female_option_xpath = '//*[@id="i9"]/div[3]/div'
    lgbt_option_xpath = '//*[@id="i12"]/div[3]/div'
    gender = [
        male_option_xpath, #ชาย
        female_option_xpath, #หญิง
        lgbt_option_xpath #LGBT
            ]

    gender_radio = [41, 53, 6]  # ส่วนส่วนเพส

    random_gender = random.choices(gender, weights= gender_radio, k=1)[0] #สุ่มเพศโดยใช้สัดส่วน
    gender_random_xpath = driver.find_element(By.XPATH, random_gender)

    if random_gender == male_option_xpath:
        current_gender = 'ชาย'
        male_count += 1
    elif random_gender == female_option_xpath:
        current_gender = 'หญิง'
        female_count += 1
    else:
        current_gender = 'LGBT'
        lgbt_count += 1
    gender_random_xpath.click()
    print(f"เลือกเพศ{current_gender}เรียบร้อยแล้ว")

#--------------------------------------------------------------------------------------------------------

    #อายุ
    age_xpath = '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input'
    age_random = random.randint(18,25) #สุ่มช่วงอายุ
    age_field = driver.find_element(By.XPATH, age_xpath)
    age_field.send_keys(str(age_random))

# --------------------------------------------------------------------------------------------------------

    #ชั้นปี
    first_year = '//*[@id="i25"]/div[3]/div'
    second_year = '//*[@id="i28"]/div[3]/div'
    third_year = '//*[@id="i31"]/div[3]/div'
    fourth_year = '//*[@id="i34"]/div[3]/div'
    year = [
        first_year,     #ปี 1
        second_year,    #ปี 2
        third_year,     #ปี 3
        fourth_year     #ปี 4
            ]

    year_radio = [4,3,3,1]
    random_year = random.choices(year, weights=year_radio, k=1)[0]
    year_random_xpath = driver.find_element(By.XPATH, random_year)
    driver.execute_script("arguments[0].scrollIntoView(true);", year_random_xpath) #เลื่อนเว็บไปหาตำแหน่งของชั้นปี
    time.sleep(0.5)
    year_random_xpath.click()

# --------------------------------------------------------------------------------------------------------

    #คณะ
    faculty_trigger_xpath = '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[4]/div/div/div[2]/div/div[1]/div[1]/div[1]'
    faculty_trigger =  driver.find_element(By.XPATH, faculty_trigger_xpath)
    driver.execute_script("arguments[0].click();", faculty_trigger)
    time.sleep(0.5)
    faculties = [
        '//div[@role="option"]//span[text()="บริหารธุรกิจ"]',
        '//div[@role="option"]//span[text()="ศิลปศาสตร์"]'
    ]
    faculties_radio = [6,3]
    random_faculty = random.choices(faculties, weights=faculties_radio,k=1)[0]
    faculty_random_xpath = driver.find_element(By.XPATH, random_faculty)
    driver.execute_script("arguments[0].click();", faculty_random_xpath)

# --------------------------------------------------------------------------------------------------------

    #สาขา
    acc_depart = '//*[@id="i47"]/div[3]/div'
    dm_depart = '//*[@id="i50"]/div[3]/div'
    be_depart = '//*[@id="i53"]/div[3]/div'
    mi_depart = '//*[@id="i56"]/div[3]/div'
    dit_depart = '//*[@id="i59"]/div[3]/div'
    bac_depart = '//*[@id="i62"]/div[3]/div'
    chi_depart = '//*[@id="i65"]/div[3]/div'
    jap_depart = '//*[@id="i68"]/div[3]/div'
    eic_depart = '//*[@id="i71"]/div[3]/div'

    bus_department = [
        acc_depart, #การบัญชี
        dm_depart,  #การตลาดดิจิทัล
        be_depart,  #ภาษาอังกฤษธุรกิจ
        mi_depart,  #นวัตกรรมการจัดการ
        dit_depart, #เทคโนโลยีสารสนเทศดิจิทัล
        bac_depart, #บริหารธุรกิจ (หลักสูตรภาษาจีน)
    ]
    li_department = [
        chi_depart, #จีน
        jap_depart, #ภาษาญี่ปุ่น
        eic_depart  #ภาษาอังกฤษเพื่อการสื่อสารสากล]
    ]

    if random_faculty == '//div[@role="option"]//span[text()="บริหารธุรกิจ"]':
        department = bus_department
    else:
        department = li_department

    random_department = random.choice(department)
    department_random_xpath = driver.find_element(By.XPATH, random_department)
    driver.execute_script("arguments[0].scrollIntoView(true);", department_random_xpath)
    time.sleep(0.5)
    department_random_xpath.click()

# --------------------------------------------------------------------------------------------------------

    #ไปหน้า 2
    next_button_xpath = '//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div/span'

    try:
        next_button = driver.find_element(By.XPATH, next_button_xpath)
        next_button.click()
        print("ไปหน้าถัดไป")
        time.sleep(1)
    except Exception as e:
        print(f"หาปุ่มถัดไปไม่เจอ: {e}")

# --------------------------------------------------------------------------------------------------------

    #แพลตฟอร์มที่ใช้มากที่สุด
    twitter = '//*[@id="i6"]/div[3]/div'
    facebook = '//*[@id="i9"]/div[3]/div'
    instagram = '//*[@id="i12"]/div[3]/div'
    tiktok = '//*[@id="i15"]/div[3]/div'

    platform = [
        twitter,
        facebook,
        instagram,
        tiktok
    ]

    random_platform = random.choice(platform)
    platform_random_xpath = driver.find_element(By.XPATH, random_platform)
    platform_random_xpath.click()

# --------------------------------------------------------------------------------------------------------

    #อุปกรณ์ที่ใช้
    smartphone = '//*[@id="i27"]/div[2]'
    tablet = '//*[@id="i30"]/div[2]'
    computer = '//*[@id="i33"]/div[2]'
    labtop = '//*[@id="i36"]/div[2]'

    phone_element = driver.find_element(By.XPATH, smartphone)
    driver.execute_script("arguments[0].click();", phone_element)

    other_devices = [tablet,computer,labtop]
    extra_devices = random.randint(0, len(other_devices))

    if extra_devices > 0:
        selected_extra = random.sample(other_devices, extra_devices)

        for xpath in selected_extra:
            extra_element = driver.find_element(By.XPATH, xpath)
            driver.execute_script("arguments[0].click();", extra_element)

    print(f"เลือกอุปกรณ์เรียบร้อยแล้ว (เลือกเพิ่ม {extra_devices} อย่าง)")

# --------------------------------------------------------------------------------------------------------

    #most time used
    midtomor = '//*[@id="i47"]/div[3]/div'
    mortoaf = '//*[@id="i50"]/div[3]/div/div'
    aftoev = '//*[@id="i53"]/div[3]/div'
    evtoni = '//*[@id="i56"]/div[3]/div'
    nitomid = '//*[@id="i59"]/div[3]/div'

    used_time = [
        midtomor,   #00.00 - 08.00
        mortoaf,    #08.00 - 12.00
        aftoev,     #12.00 - 16.00
        evtoni,     #16.00 - 20.00
        nitomid     #20.00 - 00.00
    ]
    used_time_radio = [0,3,2,3,2]
    random_used_time = random.choices(used_time,weights=used_time_radio,k=1)[0]
    used_time_xpath = driver.find_element(By.XPATH, random_used_time)
    driver.execute_script("arguments[0].click();", used_time_xpath)

# --------------------------------------------------------------------------------------------------------

    #ระยะเวลาที่ใช้ต่อวัน
    lessone = '//*[@id="i67"]/div[3]/div'
    onetothree = '//*[@id="i70"]/div[3]/div'
    threetofive = '//*[@id="i73"]/div[3]/div'
    morefive = '//*[@id="i76"]/div[3]/div'

    arg_time = [
        lessone,        #น้อยกว่า 1 ชม
        onetothree,     #1 - 3 ชม
        threetofive,    #3 - 5 ชม
        morefive        #มากกว่า 5 ชม
    ]
    arg_time_radio = [1,1,3,5]
    random_arg_time = random.choices(arg_time, weights=arg_time_radio, k=1)[0]
    arg_time_xpath = driver.find_element(By.XPATH, random_arg_time)
    driver.execute_script("arguments[0].scrollIntoView(true);", arg_time_xpath)
    time.sleep(0.5)
    arg_time_xpath.click()

# --------------------------------------------------------------------------------------------------------

    #used purpose
    study = '//*[@id="i85"]/div[3]'
    entertain = '//*[@id="i88"]/div[2]'
    info = '//*[@id="i91"]/div[2]'
    contact = '//*[@id="i94"]/div[2]'
    trade = '//*[@id="i97"]/div[2]'

    purpose = [
        study,      #เพื่อการศึกษา เช่น ค้นคว้าข้อมูล ส่งงาน ติดต่ออาจารย์
        entertain,  #เพื่อความบันเทิง เช่น ดูหนัง ฟังเพลง เล่นเกม
        info,       #เพื่อติดตามข่าวสารและเหตุการณ์ปัจจุบัน
        contact,    #เพื่อการติดต่อสื่อสารกับเพื่อน / ครอบครัว
        trade       #เพื่อการซื้อ - ขายสินค้าออนไลน์
    ]

    multi_purpose = random.randint(1,len(purpose))

    selected_purpose = random.sample(purpose, multi_purpose)

    for purpose_xpath in selected_purpose:
        purpose_element = driver.find_element(By.XPATH, purpose_xpath)
        driver.execute_script("arguments[0].click();", purpose_element)

# --------------------------------------------------------------------------------------------------------

    #ไปหน้า 3
    next_button_xpath = '//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div[2]/span'

    try:
        next_button = driver.find_element(By.XPATH, next_button_xpath)
        next_button.click()
        print("ไปหน้าถัดไป")
        time.sleep(2)
    except Exception as e:
        print(f"หาปุ่มถัดไปไม่เจอ: {e}")

# --------------------------------------------------------------------------------------------------------
    #ประเมิณ 20 ข้อ
    for question_num in range(3, 27):

        random_score = random.randint(1, 5)

        score_path = f'//*[@id="mG61Hd"]/div[2]/div/div[2]/div[{question_num}]/div/div/div[2]/div/span/div/label[{random_score}]/div[2]/div/div/div[3]/div'

        try:
            score_element = driver.find_element(By.XPATH, score_path)
            driver.execute_script("arguments[0].scrollIntoView(true);", score_element)
            time.sleep(0.5)
            driver.execute_script("arguments[0].click();", score_element)
        except Exception as e:
            print("next SECTION")
    print("ทำ 20 ข้อเสร็จแล้ว")

# --------------------------------------------------------------------------------------------------------

    #ไปหน้า 4
    next_button_xpath = '//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div[2]/span'

    try:
        next_button = driver.find_element(By.XPATH, next_button_xpath)
        next_button.click()
        print("ไปหน้าถัดไป")
        time.sleep(1)
    except Exception as e:
        print(f"หาปุ่มถัดไปไม่เจอ: {e}")

# --------------------------------------------------------------------------------------------------------

    #ไปหน้า 5
    next_button_xpath = '//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div[2]/span'

    try:
        next_button = driver.find_element(By.XPATH, next_button_xpath)
        next_button.click()
        print("ไปหน้าถัดไป")
        time.sleep(1)
    except Exception as e:
        print(f"หาปุ่มถัดไปไม่เจอ: {e}")

# --------------------------------------------------------------------------------------------------------

    #ส่งข้อมูล
    next_button_xpath = '//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div[2]/span'

    try:
        next_button = driver.find_element(By.XPATH, next_button_xpath)
        next_button.click()
        print("ไปหน้าถัดไป")
        time.sleep(1)
    except Exception as e:
        print(f"หาปุ่มถัดไปไม่เจอ: {e}")

# --------------------------------------------------------------------------------------------------------

time.sleep(random.uniform(1,3))
print(f"คะแนนทั้งหมด ชาย: {male_count} หญิง: {female_count} LGBT: {lgbt_count}")
print(f"เสร็จสิ้นทั้งหมด {i+1}")

