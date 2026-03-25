"""Lightweight Python client for Star Wars API (SWAPI)."""
import requests

BASE = "https://swapi.dev/api"

class SWAPIClient:
    def __init__(self, timeout=15):
        self.timeout = timeout

    def _get(self, path, params=None):
        r = requests.get(f"{BASE}{path}", params=params, timeout=self.timeout)
        r.raise_for_status()
        return r.json()

    def person(self, pid):
        d = self._get(f"/people/{pid}/")
        return {"name": d["name"], "height": d["height"], "mass": d["mass"],
                "hair_color": d["hair_color"], "birth_year": d["birth_year"], "gender": d["gender"]}

    def planet(self, pid):
        d = self._get(f"/planets/{pid}/")
        return {"name": d["name"], "population": d["population"], "climate": d["climate"],
                "terrain": d["terrain"], "diameter": d["diameter"]}

    def starship(self, sid):
        d = self._get(f"/starships/{sid}/")
        return {"name": d["name"], "model": d["model"], "manufacturer": d["manufacturer"],
                "max_speed": d["max_atmosphering_speed"], "crew": d["crew"], "passengers": d["passengers"]}

    def film(self, fid):
        d = self._get(f"/films/{fid}/")
        return {"title": d["title"], "episode": d["episode_id"], "director": d["director"],
                "release_date": d["release_date"], "opening_crawl": d["opening_crawl"][:200]}

    def species(self, sid):
        d = self._get(f"/species/{sid}/")
        return {"name": d["name"], "classification": d["classification"],
                "language": d["language"], "average_lifespan": d["average_lifespan"]}

    def vehicle(self, vid):
        d = self._get(f"/vehicles/{vid}/")
        return {"name": d["name"], "model": d["model"], "manufacturer": d["manufacturer"],
                "max_speed": d["max_atmosphering_speed"]}

    def _search(self, resource, query):
        d = self._get(f"/{resource}/", {"search": query})
        return d.get("results", [])

    def search_people(self, query):
        return [{"name": p["name"], "birth_year": p["birth_year"]} for p in self._search("people", query)]

    def search_planets(self, query):
        return [{"name": p["name"], "population": p["population"]} for p in self._search("planets", query)]

    def search_starships(self, query):
        return [{"name": s["name"], "model": s["model"]} for s in self._search("starships", query)]

if __name__ == "__main__":
    c = SWAPIClient()
    luke = c.person(1)
    print(f"{luke['name']} — {luke['height']}cm, {luke['birth_year']}")
    for p in c.search_people("darth"):
        print(f"  {p['name']}")
