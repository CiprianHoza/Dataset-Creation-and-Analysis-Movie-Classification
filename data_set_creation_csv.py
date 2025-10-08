import requests
import time
import csv
import re

api_key="******"  #can't really put that here now
input="date_titluri.txt"
output="dataset_filme.csv"

def obtinere_premii(premii):
    if not premii:
        return 0, 0
    numar_premii=list(map(int, re.findall(r'\d+', premii)))
    ok=int('Oscar' in premii and 'Won' in premii)
    return sum(numar_premii), ok

def film_data(titlu):
    url="http://www.omdbapi.com/"
    params={
        "t":titlu,
        "apikey":api_key
    }
    response=requests.get(url, params=params)
    data=response.json()
    if data.get("Response")=="False":
        return None
    premii=data.get("Awards", "")
    numar_premii, oscar=obtinere_premii(premii)
    try:
        return {
            "Titlu":data.get("Title"),
            "An_aparitie":data.get("Year"),
            "Durata_film":int(data.get("Runtime", "0 min").split()[0]),
            "Gen":data.get("Genre", "").split(",")[0].strip(),
            "Limba":data.get("Language", "").split(",")[0].strip(),
            "Tara":data.get("Country", "").split(",")[0].strip(),
            "Rating_Imdb":float(data.get("imdbRating", 0)),
            "Metascore":int(data.get("Metascore", 0)) if data.get("Metascore", "N/A")!="N/A" else 0,
            "Numar_premii":numar_premii,
            "Are_oscar":oscar,
            "Film_bun?":int(float(data.get("imdbRating", 0))>=7.5)
        }
    except:
        return None

def dataset_csv(input, output, filme_max=700):
    with open(input, encoding='utf-8') as f:
        titluri=[line.strip() for line in f.readlines() if line.strip()]
    fieldnames=[
        "Titlu", "An_aparitie", "Durata_film", "Gen", "Limba", "Tara", "Rating_Imdb",
        "Metascore", "Numar_premii", "Are_oscar", "Film_bun?"
    ]
    with open(output, "w", newline='', encoding="utf-8") as csvfile:
        writer=csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        count=0
        for titlu in titluri:
            film_date=film_data(titlu)
            if film_date:
                writer.writerow(film_date)
                count+=1
            time.sleep(0.3)
            if count>=filme_max:
                break

dataset_csv(input, output)
