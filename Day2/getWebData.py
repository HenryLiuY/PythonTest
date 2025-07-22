import requests
from bs4 import BeautifulSoup

url = "https://www.baidu.com/"

response = requests.get(url)
if response.status_code == 200:
    print("response.text: ", response.text)
    soup = BeautifulSoup(response.text, "html.parser")
    links = soup.find_all("a")
    for link in links:
        print(link.get("href"))
        print(link.get("name"))
        print(link.get("class"))
else:
    print("Request failed.")