from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from time import sleep
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
import csv


#1. khai báo browser
service = Service(ChromeDriverManager().install())
browser = webdriver.Chrome(service=service)

#2. Mở URL
browser.get("https://web.facebook.com/MTP.Fan/posts/pfbid025yxAjyZpo2MNByhQGJvubrWN1YqokZk35JAUmFQz65GZZHng3vooNkknYDhwptsVl?__cft__[0]=AZWCyRj2lgYkwgSc93SqEy8K2UnKG6-SW2ahocOXX2Ph7YqZdlUyCQ7aWx2yvdOIyW-fLdWP7zjzsQdPUYLJwzI2IaEXWtgUOZ-mmOAMxStrGsHU-MssYJR4E6XwyQ3Yipso85oPHMDPxd5yMiLcySp-Ubodq4-UTQb7Y-tBhT4Cvw&__tn__=%2CO%2CP-R")

#3. Lấy link hiện cmt
# chọn cmt phù hợp nhất
wait = WebDriverWait(browser, 15)   # chờ tối đa 15s
showcomment_link = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//span[contains(.,'Phù hợp nhất') or contains(.,'Most relevant')]"))
)
showcomment_link.click()
sleep(5)

# Scroll xuống liên tục để load thêm comment
last_height = browser.execute_script("return document.body.scrollHeight")
while True:
    browser.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    sleep(3)  # chờ FB load thêm dữ liệu
    new_height = browser.execute_script("return document.body.scrollHeight")
    if new_height == last_height:   # không tăng nữa => đã tải hết
        break
    last_height = new_height

# Click nút "Xem thêm bình luận" (nếu có) để mở reply ẩn
while True:
    try:
        more_button = browser.find_element(By.XPATH, "//span[contains(text(),'Xem thêm bình luận')]")
        browser.execute_script("arguments[0].click();", more_button)
        sleep(2)
    except NoSuchElementException:
        break  # không còn nút thì dừng

#3. Tìm tất cả các cmt và in ra màn hình (hoặc file)
# comment_list = browser.find_elements(By.XPATH,"//div[@aria-label='Phù hợp nhất']")

comment_list = browser.find_elements(
    By.XPATH,
    "//div[@role='article']//span[@dir='auto' and not(ancestor::div[@aria-label='Viết bình luận'])]"
)

#in từng bình luận
comments_text =[]
for comment in comment_list:
    text = comment.text.strip()
    if text:
        print(text)
        comments_text.append([text])

#4. Ghi vào file CSV
with open("comments.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Comment"])     # header
    writer.writerows(comments_text)  # ghi từng dòng
sleep(5)
#5. Đóng browser
browser.close()

# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.common.exceptions import NoSuchElementException
# from time import sleep
# import csv

# # 1️⃣ Khai báo browser
# service = Service(ChromeDriverManager().install())
# browser = webdriver.Chrome(service=service)

# # 2️⃣ Mở link bài viết
# browser.get("https://web.facebook.com/MTP.Fan/posts/pfbid025yxAjyZpo2MNByhQGJvubrWN1YqokZk35JAUmFQz65GZZHng3vooNkknYDhwptsVl")

# wait = WebDriverWait(browser, 20)

# # 3️⃣ Mở menu để đổi chế độ bình luận
# menu = wait.until(
#     EC.element_to_be_clickable((By.XPATH, "//span[contains(.,'Phù hợp nhất') or contains(.,'Most relevant')]"))
# )
# browser.execute_script("arguments[0].click();", menu)
# sleep(2)

# # 4️⃣ Chọn “Tất cả bình luận”
# all_comments = wait.until(
#     EC.element_to_be_clickable((By.XPATH, "//span[contains(.,'Tất cả bình luận') or contains(.,'All comments')]"))
# )
# browser.execute_script("arguments[0].click();", all_comments)
# sleep(3)

# # 5️⃣ Cuộn trang liên tục để load thêm bình luận
# last_height = browser.execute_script("return document.body.scrollHeight")
# while True:
#     browser.execute_script("window.scrollTo(0, document.body.scrollHeight);")
#     sleep(3)
#     new_height = browser.execute_script("return document.body.scrollHeight")
#     if new_height == last_height:  # không còn nội dung mới
#         break
#     last_height = new_height

# # 6️⃣ Click nhiều lần “Xem thêm bình luận”
# while True:
#     try:
#         more_button = browser.find_element(
#             By.XPATH,
#             "//span[contains(text(),'Xem thêm bình luận') or contains(text(),'View more comments')]"
#         )
#         browser.execute_script("arguments[0].click();", more_button)
#         sleep(2)
#     except NoSuchElementException:
#         break

# # 7️⃣ Thu thập bình luận
# comments_text = []
# comment_list = browser.find_elements(
#     By.XPATH,
#     "//div[@role='article']//span[@dir='auto' and not(ancestor::div[@aria-label='Viết bình luận'])]"
# )
# for comment in comment_list:
#     text = comment.text.strip()
#     if text:
#         print(text)
#         comments_text.append([text])

# # 8️⃣ Ghi vào file CSV
# with open("comments.csv", "w", newline="", encoding="utf-8") as f:
#     writer = csv.writer(f)
#     writer.writerow(["Comment"])
#     writer.writerows(comments_text)

# print(f"✅ Đã lưu {len(comments_text)} bình luận vào comments.csv")

# sleep(5)
# browser.quit()
