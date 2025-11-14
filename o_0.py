import requests
from bs4 import BeautifulSoup

headers = {
    "User-Agent": "Mozilla/5.0"
}

list = []

for page in range(1, 24):
    print(f"Страница: {page}")

    url = "https://bdu.fstec.ru/threat?page=" + str(page)
    responce = requests.get(url, headers=headers, verify=False)
    soup = BeautifulSoup(responce.text, "lxml")

    tr = soup.find_all("tr")

    for td in tr:
        td_name = td.find("td", class_="col-lg-2 col-xs-4")
        td_description = td.find("td", class_="col-lg-10 col-xs-8")

        if td_name and td_description:
            name = td_name.get_text(strip=True)
            description = td_description.get_text(strip=True)

            list.append((name, description))

            print(name, "\n", description)

print(f"\n Кол-во угроз: {len(list)}")