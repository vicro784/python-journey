from serpapi import GoogleSearch
import csv

def buscar_leads_profesional():
    params = {
      "engine": "google_maps",
      "q": "inmobiliarias en CDMX",
      "type": "search",
      "api_key": "5ae4e95c4eaef3858db70878045955024dcca5d2aa867a36565cbaccb468da18" 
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
        writer.writerow(['Nombre', 'Dirección', 'Teléfono', 'Rating'])
        
        for lugar in lugares:
            nombre = lugar.get('title', 'N/A')
            dir = lugar.get('address', 'N/A')
            tel = lugar.get('phone', 'N/A')
            rating = lugar.get('rating', 'N/A')
            writer.writerow([nombre, dir, tel, rating])
    
    print(f"¡Éxito! Se extrajeron {len(lugares)} inmobiliarias reales en data/leads_profesionales.csv")

if __name__ == "__main__":
    buscar_leads_profesional()