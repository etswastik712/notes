"""Save plain-text Wikipedia articles (CC BY-SA 4.0) for the Global Circulation sub-vault, with revision ids.   .venv/bin/python -I scripts/gc_fetch_wiki.py"""
import csv, os, re, time, requests
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
OUT = os.path.join(ROOT, "earth-and-climate/climate/books/circulation-air-sea/wiki"); os.makedirs(OUT, exist_ok=True)
T = """Atmospheric circulation|Hadley cell|Walker circulation|Intertropical Convergence Zone|Jet stream|Baroclinic instability|Baroclinity|Rossby wave|Kelvin wave|Equatorial wave|Equatorial Rossby wave|Potential vorticity|Thermal wind|Geostrophic current|Primitive equations|Shallow water equations|Beta plane|Rossby radius of deformation|Eady model|Eliassen–Palm flux|Lorenz energy cycle|Available potential energy|Storm track|Extratropical cyclone|Blocking (meteorology)|Polar vortex|Sudden stratospheric warming|Quasi-biennial oscillation|Brewer–Dobson circulation|Semiannual oscillation|Arctic oscillation|North Atlantic oscillation|Antarctic oscillation|Pacific–North American teleconnection pattern|Teleconnection|El Niño–Southern Oscillation|Bjerknes feedback|Indian Ocean Dipole|Pacific decadal oscillation|Atlantic multidecadal oscillation|Tropical Atlantic variability|Atlantic Equatorial mode|Madden–Julian oscillation|Monsoon|Monsoon of South Asia|South Asian monsoon|Somali Current|Findlater jet|Tropical Easterly Jet|Thermohaline circulation|Atlantic meridional overturning circulation|Antarctic Circumpolar Current|Southern Ocean overturning circulation|Antarctic bottom water|North Atlantic Deep Water|Ekman transport|Ekman spiral|Ekman layer|Sverdrup balance|Ocean gyre|Boundary current|Gulf Stream|Kuroshio Current|Agulhas Current|Upwelling|Coastal upwelling of the South Eastern Arabian Sea|Mixed layer|Thermocline|Barrier layer (oceanography)|Langmuir circulation|Mesoscale ocean eddies|Eddy (fluid dynamics)|Internal wave|Internal tide|Sea surface temperature|Marine heatwave|Ocean heat content|Earth's energy budget|Bowen ratio|Sensible heat|Latent heat|Drag coefficient|Wind stress|Log wind profile|Monin–Obukhov similarity theory|Obukhov length|Planetary boundary layer|Sea spray|Wind wave|Ocean surface topography|Argo (oceanography)|Scatterometer|Tropical cyclone|Maximum potential intensity|Tropical cyclones and climate change|Rapid intensification|Water cycle|Moisture advection|Atmospheric river|Clausius–Clapeyron relation|Effects of climate change on the water cycle|Arctic amplification|Polar amplification|General circulation model|Coupled Model Intercomparison Project|Atmospheric reanalysis|Ocean general circulation model|Slab ocean model|Subtropical ridge|Horse latitudes|Westerlies|Trade winds|Subantarctic Mode Water|Subtropical front|Wave–current interaction|Air–sea interaction|Gas transfer velocity|Biological pump|Solubility pump|Oceanic carbon cycle|Dansgaard–Oeschger event|Heinrich event|Younger Dryas|Tipping points in the climate system|Sahel drought|Indian Ocean Gyre|Bay of Bengal|Arabian Sea|Stochastic resonance|Recharge oscillator|Pacific Meridional Mode|Hurricane Heat Potential|Cold blob|Great Ocean Conveyor|Roaring Forties|Dipole model of the Earth's magnetic field""".split("|")[:-1]
S = requests.Session()
def call(t):
    """One request at a time; wait as long as the server asks after a 429."""
    for _ in range(5):
        time.sleep(1.0); r = S.get("https://en.wikipedia.org/w/api.php", params=dict(action="query", prop="extracts|revisions", rvprop="ids|timestamp", explaintext=1, redirects=1, titles=t, format="json"), headers={"User-Agent": "study-notes-fetch/1.0 (offline personal study)"}, timeout=20)
        if r.status_code == 200: return r
        time.sleep(float(r.headers.get("Retry-After", 30)) + 1)
    raise RuntimeError(r.status_code)
def get(t):
    try:
        r = call(t); p = next(iter(r.json()["query"]["pages"].values()))
    except Exception as e: return [t, "", "", "", f"error {type(e).__name__}"]
    txt = p.get("extract") or ""
    if len(txt) < 300: return [t, "", "", "", "missing"]
    rev = p["revisions"][0]; fn = re.sub(r"[^\w\- ()]", "-", p["title"]) + ".txt"
    open(os.path.join(OUT, fn), "w").write(f"{p['title']}\nhttps://en.wikipedia.org/w/index.php?oldid={rev['revid']}  ({rev['timestamp']})  CC BY-SA 4.0\n\n{txt}")
    return [t, fn, rev["revid"], len(txt.split()), "ok"]
old = {r["asked"]: list(r.values()) for r in csv.DictReader(open(os.path.join(OUT, "wiki-manifest.csv")))} if os.path.exists(os.path.join(OUT, "wiki-manifest.csv")) else {}
rows = [old[t] if t in old and old[t][4] == "ok" else get(t) for t in T]
with open(os.path.join(OUT, "wiki-manifest.csv"), "w", newline="") as f: csv.writer(f).writerows([["asked", "file", "revision", "words", "status"]] + rows)
print(sum(r[4] == "ok" for r in rows), "of", len(rows), "words", sum(int(r[3] or 0) for r in rows)); print("not saved:", [(r[0], r[4]) for r in rows if r[4] != "ok"])
