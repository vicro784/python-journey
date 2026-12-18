import requests
from bs4 import BeautifulSoup
import csv

def extraer_leads():
    # Usaremos una web de ejemplo de scraping
    url = "https://quotes.toscrape.com/" 
    print(f"Scrapeando {url}...")
    
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    
    leads = []
    # En la web de ejemplo, buscamos 'quotes'
    for quote in soup.find_all('div', class_='quote'):
        text = quote.find('span', class_='text').text
        author = quote.find('small', class_='author').text
        leads.append([author, text])
    
    # Guardar en CSV
    with open('data/leads.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Nombre', 'Dato'])
        writer.writerows(leads)
    
    print(f"¡Éxito! Se extrajeron {len(leads)} leads en data/leads.csv")

if __name__ == "__main__":
    extraer_leads()