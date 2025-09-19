import requests


url = "https://nzm.mould.cn/img/年度报表.aca97d0b.png"
response = requests.get(url)
print(response.status_code)
print(response.content)

with open('年度报表.png', 'wb') as f:
    f.write(response.content)

