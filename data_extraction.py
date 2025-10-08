import requests
import time

api_key="fad44245e181a653f134dbd32bb8af87"
output="date_titluri.txt"

def extragere_titluri(pagini=50):
    url="https://api.themoviedb.org/3/movie/popular"
    titluri=[]
    for pagina in range(1, pagini+1):
        params={
            "api_key":api_key,
            "language":"en-US",
            "page":pagina
        }
        response=requests.get(url, params=params)
        data=response.json()
        for film in data.get("results", []):
            titlu=film.get("title")
            if titlu:
                titluri.append(titlu.strip())
        time.sleep(0.3)
    return titluri

def salvare_titluri(titluri, filename=output):
    with open(filename, "w", encoding="utf-8") as f:
        for titlu in titluri:
            f.write(titlu+"\n")

filme=extragere_titluri(pagini=50)
salvare_titluri(filme)
