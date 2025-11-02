import pyautogui as pa
import time
import requests

pa.PAUSE = 1
pa.FAILSAFE = True  

pa.press('win')
pa.write('edge')
pa.press('ENTER')
pa.write('https://en.onlinesoccermanager.com/Login')
pa.press('ENTER')
time.sleep(5)

pa.click(x=892, y=617)
pa.write('login')
time.sleep(3)
pa.click(x=855, y=678)
pa.write('senha')
time.sleep(1)
pa.click(x=968, y=773)

time.sleep(2)
pa.click(x=1158, y=480)
time.sleep(5)
pa.click(x=1309, y=421)
time.sleep(5)

screenshot_path_1 = 'osm_screenshot_1.png'
pa.screenshot(screenshot_path_1)
print(f"Primeiro print salvo: {screenshot_path_1}")

webhook_url = "https://hook.us2.make.com/0g62u5qg7pv6repl8gosra6noombgfiv"

with open(screenshot_path_1, 'rb') as img:
    response = requests.post(webhook_url, files={'file': img})

print("Print enviado pro Make. Status:", response.status_code)

time.sleep(3)
pa.click(x=1182, y=352)
time.sleep(3)

screenshot_path_2 = 'osm_screenshot_2.png'
pa.screenshot(screenshot_path_2)
print(f"Segundo print salvo: {screenshot_path_2}")

webhook_url = "https://hook.us2.make.com/0g62u5qg7pv6repl8gosra6noombgfiv"

with open(screenshot_path_1, 'rb') as img:
    response = requests.post(webhook_url, files={'file': img})

print("Print enviado pro Make. Status:", response.status_code)

time.sleep (5)
pa.click(x=1681, y=134)
pa.click(x=1535, y=456)

#troca time ceara 

time.sleep(3)
pa.click (x=1558, y=462)

time.sleep(2)
pa.click(x=1158, y=480)
time.sleep(5)
pa.click(x=1309, y=421)
time.sleep(2)

screenshot_path_1 = 'osm_screenshot_1.png'
pa.screenshot(screenshot_path_1)
print(f"Primeiro print salvo: {screenshot_path_1}")

webhook_url = "https://hook.us2.make.com/0g62u5qg7pv6repl8gosra6noombgfiv"

with open(screenshot_path_1, 'rb') as img:
    response = requests.post(webhook_url, files={'file': img})

print("Print enviado pro Make. Status:", response.status_code)

time.sleep(2)
pa.click(x=1182, y=352)
time.sleep(2)

screenshot_path_2 = 'osm_screenshot_2.png'
pa.screenshot(screenshot_path_2)
print(f"Segundo print salvo: {screenshot_path_2}")

webhook_url = "https://hook.us2.make.com/0g62u5qg7pv6repl8gosra6noombgfiv"

with open(screenshot_path_1, 'rb') as img:
    response = requests.post(webhook_url, files={'file': img})

print("Print enviado pro Make. Status:", response.status_code)




