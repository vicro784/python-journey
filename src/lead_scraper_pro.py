from serpapi import GoogleSearch
import csv
import os

def buscar_leads_profesional():
    params = {
      "engine": "google_maps",
      "q": "inmobiliarias en CDMX",
      "type": "search",
      "api_key": os.getenv("SERPAPI_API_KEY")
    }

    print("Consultando datos profesionales de Google Maps...")
    search = GoogleSearch(params)
    results = search.get_dict()
    
    lugares = results.get("local_results", [])
    
    if not lugares:
        print("No se encontraron resultados.")
        return

    # Guardar en CSV
    with open('data/leads_profesionales.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Nombre', 'DirecciÃ³n', 'TelÃ©fono', 'Rating'])
        
        for lugar in lugares:
            nombre = lugar.get('title', 'N/A')
            dir = lugar.get('address', 'N/A')
            tel = lugar.get('phone', 'N/A')
            rating = lugar.get('rating', 'N/A')
            writer.writerow([nombre, dir, tel, rating])
    
    print(f"Â¡Ã‰xito! Se extrajeron {len(lugares)} inmobiliarias reales en data/leads_profesionales.csv")

if __name__ == "__main__":
    buscar_leads_profesional()

