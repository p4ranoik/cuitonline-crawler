import requests
import json
from bs4 import BeautifulSoup
import csv
import random
import time



FIRST_DOCUMENT_NUMBER = 30000000 
DOCUMENT_NUMBER_QUANTITY = 100

CSV_FILE_NAME = "personas.csv"
NOT_FOUND_RESULTS_MSG = 'Su búsqueda no obtuvo resultados' 

payload = ""
headers = {
    "cookie": "_co=29019965; nu-reward-usage=WyJzZWFyY2giXQ%253D%253D; search_oldcomer=1",
    "Cookie": "c8431157ce960a91b8f2dbc22e9cd3d5_id=7679568; c8431157ce960a91b8f2dbc22e9cd3d5_hash=7f8587d4a1ad1fdee3a8458a2da71af8",
    "Referer": "https://www.cuitonline.com/",
    "User-Agent": "insomnia/12.4.0"
}

def get_response(service_url):
    return requests.request("GET", service_url, data=payload, headers=headers)

def build_url(dni):
    return f"https://www.cuitonline.com/api/pigeon-content//search/{dni}/anonymous/1"

def get_processed_data_list(response_text):
    if (NOT_FOUND_RESULTS_MSG in response_text):
        print("No se encontraron resultados")
        return []

    data = json.loads(response_text)
    html_content = data["content"]
    soup = BeautifulSoup(html_content, "html.parser")

    nombre = soup.find("h2", class_="denominacion").get_text(strip=True)
    cuil = soup.find("span", class_="cuit").get_text(strip=True)

    print(f"Nombre: {nombre}")
    print(f"CUIL: {cuil}")

    return [nombre, cuil]

def generate_csv_file(result):
    with open(CSV_FILE_NAME, "w", newline="", encoding="utf-8") as result_archive:
        writer_archive = csv.writer(result_archive)
        writer_archive.writerows(result)
    print(f"Se generó archivo {CSV_FILE_NAME}")

def generate_random_pause():
    random_pause = random.uniform(1.5, 4.5)
    time.sleep(random_pause)

def main():
    #document_number = 47000002
    document_number = FIRST_DOCUMENT_NUMBER
    
    result = []

    for i in range(DOCUMENT_NUMBER_QUANTITY):
        service_url = build_url(document_number)
        response = get_response(service_url)

        person_list = get_processed_data_list(response.text)

        if person_list:
            result.append(person_list)

        generate_random_pause()
        document_number = document_number + 1

    generate_csv_file(result)

main()
