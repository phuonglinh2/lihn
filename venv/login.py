from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from time import sleep
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


# 1. Khai báo biến browser
service = Service(ChromeDriverManager().install())
browser = webdriver.Chrome(service=service)

#2. Mở thử 1 trang web
browser.get('https://www.facebook.com/r.php?entry_point=login')

# 2a. Điền thông tin vào ô user và pass

txtUser = browser.find_element(By.NAME,'reg_email__')
txtUser.send_keys('linhthuong251206@gmail.com') #điền username vào đây


txtPass = browser.find_element(By.NAME, "reg_passwd__")
txtPass.send_keys('Nckh@2025')

#2b. Submit form
txtPass.send_keys(Keys.ENTER)
#3. Dừng chương trình 5s
sleep(5)

#4. Đóng trình duyệt
browser.close()