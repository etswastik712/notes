"""Fetch open-access copies of the papers behind the Global Circulation sub-vault.   .venv/bin/python -I scripts/gc_fetch_papers.py
Resolves title -> OpenAlex record -> open-access PDF locations, downloads the first that is really a PDF, and writes
earth-and-climate/climate/books/circulation-air-sea/papers-manifest.csv (including the ones with no free copy: 'none').
Downloads are gitignored (<area>/*/books/). Re-running skips files already present. No personal data is sent."""
import csv, difflib, json, os, re, sys, time, unicodedata
from concurrent.futures import ThreadPoolExecutor
import requests
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
BASE = os.path.join(ROOT, "earth-and-climate/climate/books/circulation-air-sea")
OUT = os.path.join(BASE, "papers"); os.makedirs(OUT, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) study-notes-fetch/1.0", "Accept": "application/pdf,*/*"}
# topic | first author | year | title
P = """
hadley|Held|1980|Nonlinear Axially Symmetric Circulations in a Nearly Inviscid Atmosphere
hadley|Lindzen|1988|Hadley Circulations for Zonally Averaged Heating Centered off the Equator
hadley|Schneider|2006|The General Circulation of the Atmosphere
hadley|Walker|2006|Eddy Influences on Hadley Circulations: Simulations with an Idealized GCM
hadley|Held|2019|100 Years of Progress in Understanding the General Circulation of the Atmosphere
hadley|Hill|2019|Theories for Past and Future Monsoon Rainfall Changes
hadley|Staten|2020|Tropical Widening: From Global Variations to Regional Impacts
hadley|Seidel|2008|Widening of the tropical belt in a changing climate
energy|Trenberth|2001|Estimates of Meridional Atmosphere and Ocean Heat Transports
energy|Trenberth|2009|Earth's Global Energy Budget
energy|Stephens|2012|An update on Earth's energy balance in light of the latest global observations
energy|Loeb|2021|Satellite and Ocean Data Reveal Marked Increase in Earth's Heating Rate
energy|Loeb|2018|Clouds and the Earth's Radiant Energy System (CERES) Energy Balanced and Filled (EBAF) Top-of-Atmosphere (TOA) Edition-4.0 Data Product
energy|Czaja|2006|The Partitioning of Poleward Heat Transport between the Atmosphere and Ocean
energy|Donohoe|2020|The Partitioning of Meridional Heat Transport from the Last Glacial Maximum to CO2 Quadrupling in Coupled Climate Models
energy|Armour|2019|Meridional Atmospheric Heat Transport Constrained by Energetics and Mediated by Large-Scale Diffusion
energy|Shaffrey|2006|Bjerknes Compensation and the Decadal Variability of the Energy Transports in a Coupled Climate Model
energy|von Schuckmann|2020|Heat stored in the Earth system: where does the energy go?
eddies|Lorenz|1955|Available Potential Energy and the Maintenance of the General Circulation
eddies|Eady|1949|Long Waves and Cyclone Waves
eddies|Charney|1947|The Dynamics of Long Waves in a Baroclinic Westerly Current
eddies|Edmon|1980|Eliassen-Palm Cross Sections for the Troposphere
eddies|Chang|2002|Storm Track Dynamics
eddies|Shaw|2016|Storm track processes and the opposing influences of climate change
eddies|Hoskins|1990|On the Existence of Storm-Tracks
eddies|Held|1994|A Proposal for the Intercomparison of the Dynamical Cores of Atmospheric General Circulation Models
eddies|Thompson|2000|Annular Modes in the Extratropical Circulation. Part I: Month-to-Month Variability
eddies|Vallis|2015|Response of the large-scale structure of the atmosphere to global warming
eddies|Kaspi|2015|Atmospheric Dynamics of Terrestrial Exoplanets over a Wide Range of Orbital and Atmospheric Parameters
itcz|Schneider|2014|Migrations and dynamics of the intertropical convergence zone
itcz|Bischoff|2014|Energetic Constraints on the Position of the Intertropical Convergence Zone
itcz|Kang|2008|The Response of the ITCZ to Extratropical Thermal Forcing: Idealized Slab-Ocean Experiments with a GCM
itcz|Kang|2018|Extratropical-Tropical Interaction Model Intercomparison Project (Etin-Mip): Protocol and Initial Results
itcz|Byrne|2018|Response of the Intertropical Convergence Zone to Climate Change: Location, Width, and Strength
itcz|Frierson|2013|Contribution of ocean overturning circulation to tropical rainfall peak in the Northern Hemisphere
itcz|Donohoe|2013|The Relationship between ITCZ Location and Cross-Equatorial Atmospheric Heat Transport: From the Seasonal Cycle to the Last Glacial Maximum
monsoon|Geen|2020|Monsoons, ITCZs, and the Concept of the Global Monsoon
monsoon|Bordoni|2008|Monsoons as eddy-mediated regime transitions of the tropical overturning circulation
monsoon|Gadgil|2018|The monsoon system: Land-sea breeze or the ITCZ?
monsoon|Boos|2010|Dominant control of the South Asian monsoon by orographic insulation versus plateau heating
monsoon|Rodwell|1996|Monsoons and the dynamics of deserts
monsoon|Webster|1998|Monsoons: Processes, predictability, and the prospects for prediction
monsoon|Mooley|1984|Fluctuations in All-India summer monsoon rainfall during 1871-1978
hydro|Held|2006|Robust Responses of the Hydrological Cycle to Global Warming
hydro|Vecchi|2007|Global Warming and the Weakening of the Tropical Circulation
hydro|Durack|2012|Ocean Salinities Reveal Strong Global Water Cycle Intensification During 1950 to 2000
hydro|Trenberth|2007|Estimates of the Global Water Budget and Its Annual Cycle Using Observational and Model Data
tropics|Matsuno|1966|Quasi-Geostrophic Motions in the Equatorial Area
tropics|Gill|1980|Some simple solutions for heat-induced tropical circulation
tropics|Kiladis|2009|Convectively coupled equatorial waves
tropics|Wheeler|1999|Convectively Coupled Equatorial Waves: Analysis of Clouds and Temperature in the Wavenumber-Frequency Domain
tropics|Zhang|2005|Madden-Julian Oscillation
tropics|Zhang|2020|Four Theories of the Madden-Julian Oscillation
tropics|Madden|1971|Detection of a 40-50 Day Oscillation in the Zonal Wind in the Tropical Pacific
tropics|Sobel|2001|The Weak Temperature Gradient Approximation and Balanced Tropical Moisture Waves
tropics|Lindzen|1987|On the Role of Sea Surface Temperature Gradients in Forcing Low-Level Winds and Convergence in the Tropics
strat|Baldwin|2001|The quasi-biennial oscillation
strat|Butchart|2014|The Brewer-Dobson circulation
strat|Baldwin|2021|Sudden Stratospheric Warmings
strat|Haynes|1991|On the "Downward Control" of Extratropical Diabatic Circulations by Eddy-Induced Mean Zonal Forces
strat|Baldwin|2001|Stratospheric Harbingers of Anomalous Weather Regimes
strat|Kidston|2015|Stratospheric influence on tropospheric jet streams, storm tracks and surface weather
enso|Bjerknes|1969|Atmospheric Teleconnections from the Equatorial Pacific
enso|Timmermann|2018|El Niño-Southern Oscillation complexity
enso|Jin|1997|An Equatorial Ocean Recharge Paradigm for ENSO. Part I: Conceptual Model
enso|Suarez|1988|A Delayed Action Oscillator for ENSO
enso|McPhaden|2006|ENSO as an Integrating Concept in Earth Science
enso|Wang|2018|A review of ENSO theories
enso|Capotondi|2015|Understanding ENSO Diversity
enso|Cai|2015|ENSO and greenhouse warming
enso|Wyrtki|1975|El Niño—The Dynamic Response of the Equatorial Pacific Ocean to Atmospheric Forcing
modes|Saji|1999|A dipole mode in the tropical Indian Ocean
modes|Schott|2009|Indian Ocean circulation and climate variability
modes|Newman|2016|The Pacific Decadal Oscillation, Revisited
modes|Mantua|1997|A Pacific Interdecadal Climate Oscillation with Impacts on Salmon Production
modes|Zhang|2019|A Review of the Role of the Atlantic Meridional Overturning Circulation in Atlantic Multidecadal Variability and Associated Climate Impacts
modes|Hurrell|1995|Decadal Trends in the North Atlantic Oscillation: Regional Temperatures and Precipitation
modes|Deser|2010|Sea Surface Temperature Variability: Patterns and Mechanisms
modes|Hasselmann|1976|Stochastic climate models Part I. Theory
modes|Frankignoul|1977|Stochastic climate models, Part II Application to sea-surface temperature anomalies and thermocline variability
modes|Cai|2019|Pantropical climate interactions
modes|Marshall|2001|North Atlantic climate variability: phenomena, impacts and mechanisms
telecon|Hoskins|1981|The Steady Linear Response of a Spherical Atmosphere to Thermal and Orographic Forcing
telecon|Wallace|1981|Teleconnections in the Geopotential Height Field during the Northern Hemisphere Winter
telecon|Trenberth|1998|Progress during TOGA in understanding and modeling global teleconnections associated with tropical sea surface temperatures
telecon|Alexander|2002|The Atmospheric Bridge: The Influence of ENSO Teleconnections on Air-Sea Interaction over the Global Oceans
telecon|Cohen|2020|Divergent consensuses on Arctic amplification influence on midlatitude severe winter weather
telecon|Held|2002|Northern Winter Stationary Waves: Theory and Modeling
gyre|Stommel|1948|The westward intensification of wind-driven ocean currents
gyre|Munk|1950|On the Wind-Driven Ocean Circulation
gyre|Sverdrup|1947|Wind-Driven Currents in a Baroclinic Ocean; with Application to the Equatorial Currents of the Eastern Pacific
gyre|Luyten|1983|The Ventilated Thermocline
gyre|Ferrari|2009|Ocean Circulation Kinetic Energy: Reservoirs, Sources, and Sinks
gyre|Hu|2015|Pacific western boundary currents and their roles in climate
gyre|Imawaki|2013|Western Boundary Currents
gyre|Risien|2008|A Global Climatology of Surface Wind and Wind Stress Fields from Eight Years of QuikSCAT Scatterometer Data
moc|Stommel|1961|Thermohaline Convection with Two Stable Regimes of Flow
moc|Munk|1998|Abyssal recipes II: energetics of tidal and wind mixing
moc|Wunsch|2004|Vertical Mixing, Energy, and the General Circulation of the Oceans
moc|Marshall|2012|Closure of the meridional overturning circulation through Southern Ocean upwelling
moc|Talley|2013|Closure of the Global Overturning Circulation Through the Indian, Pacific, and Southern Oceans: Schematics and Transports
moc|Buckley|2016|Observations, inferences, and mechanisms of the Atlantic Meridional Overturning Circulation: A review
moc|Weijer|2019|Stability of the Atlantic Meridional Overturning Circulation: A Review and Synthesis
moc|Kuhlbrodt|2007|On the driving processes of the Atlantic meridional overturning circulation
moc|van Westen|2024|Physics-based early warning signal shows that AMOC is on tipping course
moc|Ditlevsen|2023|Warning of a forthcoming collapse of the Atlantic meridional overturning circulation
moc|Caesar|2018|Observed fingerprint of a weakening Atlantic Ocean overturning circulation
moc|Rahmstorf|2002|Ocean circulation and climate during the past 120,000 years
moc|Rintoul|2018|The global influence of localized dynamics in the Southern Ocean
moc|Ferreira|2018|Atlantic-Pacific Asymmetry in Deep Water Formation
moc|Frajka-Williams|2019|Atlantic Meridional Overturning Circulation: Observed Transport and Variability
moc|Toggweiler|1995|Effect of drake passage on the global thermohaline circulation
moc|Jackson|2015|Global and European climate impacts of a slowdown of the AMOC in a high resolution GCM
flux|Large|1981|Open Ocean Momentum Flux Measurements in Moderate to Strong Winds
flux|Fairall|1996|Bulk parameterization of air-sea fluxes for Tropical Ocean-Global Atmosphere Coupled-Ocean Atmosphere Response Experiment
flux|Fairall|2003|Bulk Parameterization of Air-Sea Fluxes: Updates and Verification for the COARE Algorithm
flux|Edson|2013|On the Exchange of Momentum over the Open Ocean
flux|Large|2009|The global climatology of an interannually varying air-sea flux data set
flux|Yu|2019|Global Air-Sea Fluxes of Heat, Fresh Water, and Momentum: Energy Budget Closure and Unanswered Questions
flux|Cronin|2019|Air-Sea Fluxes With a Focus on Heat and Momentum
flux|Wanninkhof|2014|Relationship between wind speed and gas exchange over the ocean revisited
flux|Wanninkhof|2009|Advances in Quantifying Air-Sea Gas Exchange and Environmental Forcing
flux|Powell|2003|Reduced drag coefficient for high wind speeds in tropical cyclones
flux|Gentemann|2020|FluxSat: Measuring the Ocean-Atmosphere Turbulent Exchange of Heat and Moisture from Space
flux|Sroka|2021|A Review of Parameterizations for Enthalpy and Momentum Fluxes from Sea Spray in Tropical Cyclones
mixed|de Boyer Montégut|2004|Mixed layer depth over the global ocean: An examination of profile data and a profile-based climatology
mixed|Belcher|2012|A global perspective on Langmuir turbulence in the ocean surface boundary layer
mixed|Price|1986|Diurnal cycling: Observations and models of the upper ocean response to diurnal heating, cooling, and wind mixing
mixed|Sallée|2021|Summertime increases in upper-ocean stratification and mixed-layer depth
mixed|Kraus|1967|A one-dimensional model of the seasonal thermocline II. The general theory and its consequences
mixed|Alexander|1995|A Mechanism for the Recurrence of Wintertime Midlatitude SST Anomalies
couple|Small|2008|Air-sea interaction over ocean fronts and eddies
couple|Chelton|2010|Coupled Ocean-Atmosphere Interaction at Oceanic Mesoscales
couple|Seo|2023|Ocean Mesoscale and Frontal-Scale Ocean-Atmosphere Interactions and Influence on Large-Scale Climate: A Review
couple|Kwon|2010|Role of the Gulf Stream and Kuroshio-Oyashio Systems in Large-Scale Atmosphere-Ocean Interaction: A Review
couple|Czaja|2019|Simulating the Midlatitude Atmospheric Circulation: What Might We Gain From High-Resolution Modeling of Air-Sea Interactions?
couple|Minobe|2008|Influence of the Gulf Stream on the troposphere
couple|Xie|1994|A coupled ocean-atmosphere model of relevance to the ITCZ in the eastern Pacific
couple|Wallace|1989|The Influence of Sea-Surface Temperature on Surface Wind in the Eastern Equatorial Pacific: Seasonal and Interannual Variability
couple|Emanuel|1986|An Air-Sea Interaction Theory for Tropical Cyclones. Part I: Steady-State Maintenance
couple|Emanuel|2003|Tropical Cyclones
couple|Emanuel|1987|An Air-Sea Interaction Model of Intraseasonal Oscillations in the Tropics
couple|Price|1981|Upper Ocean Response to a Hurricane
couple|Barsugli|1998|The Basic Effects of Atmosphere-Ocean Thermal Coupling on Midlatitude Variability
couple|Seager|2002|Is the Gulf Stream responsible for Europe's mild winters?
carbon|Friedlingstein|2023|Global Carbon Budget 2023
carbon|DeVries|2022|The Ocean Carbon Cycle
carbon|Gruber|2019|The oceanic sink for anthropogenic CO2 from 1994 to 2007
carbon|Takahashi|2009|Climatological mean and decadal change in surface ocean pCO2, and net sea-air CO2 flux over the global oceans
change|Shepherd|2014|Atmospheric circulation as a source of uncertainty in climate change projections
change|Collins|2010|The impact of global warming on the tropical Pacific Ocean and El Niño
change|Collins|2018|Challenges and opportunities for improved understanding of regional climate dynamics
change|Xie|2010|Global Warming Pattern Formation: Sea Surface Temperature and Rainfall
change|Bony|2013|Robust direct effect of carbon dioxide on tropical circulation and regional precipitation
change|Oliver|2018|Longer and more frequent marine heatwaves over the past century
change|Holbrook|2019|A global assessment of marine heatwaves and their drivers
models|Manabe|1969|Climate Calculations with a Combined Ocean-Atmosphere Model
models|Jeevanjee|2017|A perspective on climate model hierarchies
models|Maher|2019|Model Hierarchies for Understanding Atmospheric Circulation
models|Hersbach|2020|The ERA5 global reanalysis
models|Wong|2020|Argo Data 1999-2019: Two Million Temperature-Salinity Profiles and Subsurface Velocity Observations From a Global Array of Profiling Floats
lowcloud|Klein|2017|Low-Cloud Feedbacks from Cloud-Controlling Factors: A Review
lowcloud|Kamae|2016|Recent progress toward reducing the uncertainty in tropical low cloud feedback and climate sensitivity: a review
lowcloud|Wood|2012|Stratocumulus Clouds
lowcloud|Bretherton|2015|Insights into low-latitude cloud feedbacks from high-resolution models
lowcloud|Klein|1993|The Seasonal Cycle of Low Stratiform Clouds
lowcloud|Wood|2006|On the Relationship between Stratiform Low Cloud Cover and Lower-Tropospheric Stability
lowcloud|Schneider|2019|Possible climate transitions from breakup of stratocumulus decks under greenhouse warming
lowcloud|Myers|2021|Observational constraints on low cloud feedback reduce uncertainty of climate sensitivity
seaice|Previdi|2021|Arctic amplification of climate change: a review of underlying mechanisms
seaice|Taylor|2022|Process Drivers, Inter-Model Spread, and the Path Forward: A Review of Amplified Arctic Warming
seaice|Rantanen|2022|The Arctic has warmed nearly four times faster than the globe since 1979
seaice|Timmermans|2020|Understanding Arctic Ocean Circulation: A Review of Ocean Dynamics in a Changing Climate
seaice|Eisenman|2009|Nonlinear threshold behavior during the loss of Arctic sea ice
seaice|Notz|2016|Observed Arctic sea-ice loss directly follows anthropogenic CO2 emission
seaice|Stroeve|2018|Changing state of Arctic sea ice across all seasons
seaice|Screen|2010|The central role of diminishing sea ice in recent Arctic temperature amplification
tropatl|Cabos|2019|Tropical Atlantic Variability: Observations and Modeling
tropatl|Foltz|2019|The Tropical Atlantic Observing System
tropatl|Lübbecke|2018|Equatorial Atlantic variability-Modes, mechanisms, and global teleconnections
tropatl|Chang|1997|A decadal climate variation in the tropical Atlantic Ocean from thermodynamic air-sea interactions
tropatl|Richter|2013|Multiple causes of interannual sea surface temperature variability in the equatorial Atlantic Ocean
past|McGee|2018|Hemispherically asymmetric trade wind changes as signatures of past ITCZ shifts
past|McGee|2014|Changes in ITCZ location and cross-equatorial heat transport at the Last Glacial Maximum, Heinrich Stadial 1, and the mid-Holocene
past|Menviel|2020|An ice-climate oscillatory framework for Dansgaard-Oeschger cycles
past|Pausata|2020|The Greening of the Sahara: Past Changes and Future Implications
past|Tierney|2017|Rainfall regimes of the Green Sahara
past|Tierney|2020|Past climates inform our future
past|Burls|2017|Wetter subtropics in a warmer world: Contrasting past and future hydrological cycles
past|Chiang|2012|Extratropical Cooling, Interhemispheric Thermal Gradients, and Tropical Climate Change
past|Broccoli|2006|Response of the ITCZ to Northern Hemisphere cooling
past|Lynch-Stieglitz|2017|The Atlantic Meridional Overturning Circulation and Abrupt Climate Change
"""
# Copies hosted by authors, institutions, agencies or open-access publishers ("Author|year" -> urls), tried before OpenAlex's
DIRECT = {
 "Cabos|2019": ["https://bora.uib.no/bora-xmlui/bitstream/handle/1956/21820/cabos2019tropical.pdf", "https://www.mdpi.com/2073-4433/10/9/502/pdf"],
 "Previdi|2021": ["https://par.nsf.gov/servlets/purl/10315821", "https://iopscience.iop.org/article/10.1088/1748-9326/ac1c29/pdf"],
 "Rantanen|2022": ["https://www.nature.com/articles/s43247-022-00498-3.pdf"],
 "Lübbecke|2018": ["https://oceanrep.geomar.de/id/eprint/42650/1/wcc.527.pdf"],
 "Tierney|2017": ["https://www.science.org/doi/pdf/10.1126/sciadv.1601503"],
 "Tierney|2020": ["https://par.nsf.gov/servlets/purl/10281683"],
 "Myers|2021": ["https://www.osti.gov/servlets/purl/1787191"],
 "Klein|2017": ["https://link.springer.com/content/pdf/10.1007/s10712-017-9433-3.pdf", "https://repository.library.noaa.gov/view/noaa/31044/noaa_31044_DS1.pdf"],
 "Kamae|2016": ["https://geoscienceletters.springeropen.com/counter/pdf/10.1186/s40562-016-0053-4.pdf"],
 "Taylor|2022": ["https://www.frontiersin.org/journals/earth-science/articles/10.3389/feart.2021.758361/pdf"],
 "Foltz|2019": ["https://www.frontiersin.org/articles/10.3389/fmars.2019.00206/pdf"],
 "McGee|2018": ["https://repository.library.noaa.gov/view/noaa/49480/noaa_49480_DS1.pdf"],
 "McGee|2014": ["https://core.ac.uk/download/357551671.pdf"],
 "Menviel|2020": ["https://discovery.ucl.ac.uk/10115610/1/Menviel20-accepted.pdf"],
 "Held|1980": ["https://www.gfdl.noaa.gov/bibliography/related_files/ih8001.pdf"],
 "Held|1994": ["https://www.gfdl.noaa.gov/bibliography/related_files/ih9401.pdf"],
 "Held|2002": ["https://www.gfdl.noaa.gov/bibliography/related_files/ih0202.pdf", "https://www.gfdl.noaa.gov/bibliography/related_files/ih0201.pdf"],
 "Held|2006": ["https://www.gfdl.noaa.gov/bibliography/related_files/ih0601.pdf", "https://www.gfdl.noaa.gov/bibliography/related_files/ih0602.pdf"],
 "Manabe|1969": ["https://www.gfdl.noaa.gov/bibliography/related_files/sm6903.pdf", "https://www.gfdl.noaa.gov/bibliography/related_files/sm6901.pdf"],
 "Toggweiler|1995": ["https://www.gfdl.noaa.gov/bibliography/related_files/jrt9502.pdf", "https://www.gfdl.noaa.gov/bibliography/related_files/jrt9501.pdf"],
 "Schneider|2006": ["https://courses.seas.harvard.edu/climate/eli/Courses/EPS281r/Sources/Hadley-cell/more/Schneider-2006.pdf"],
 "Schneider|2014": ["https://www.whoi.edu/cms/files/schneider14nat_285505.pdf"],
 "Staten|2020": ["https://eprints.whiterose.ac.uk/156671/14/bamsd190047.pdf"],
 "Seo|2023": ["https://hseo.whoi.edu/wp-content/uploads/sites/41/2023/02/1520-0442-JCLI-D-21-0982.1-2.pdf"],
 "Sroka|2021": ["https://par.nsf.gov/servlets/purl/10332125"],
 "van Westen|2024": ["https://arxiv.org/pdf/2308.01688"],
 "Ditlevsen|2023": ["https://arxiv.org/pdf/2304.09160"],
 "Talley|2013": ["https://www.tos.org/oceanography/assets/docs/26-1_talley.pdf"],
 "Chelton|2010": ["https://www.tos.org/oceanography/assets/docs/23-4_chelton.pdf"],
 "Friedlingstein|2023": ["https://essd.copernicus.org/articles/15/5301/2023/essd-15-5301-2023.pdf"],
 "Cronin|2019": ["https://www.frontiersin.org/articles/10.3389/fmars.2019.00430/pdf"],
 "Frajka-Williams|2019": ["https://www.frontiersin.org/articles/10.3389/fmars.2019.00260/pdf"],
 "Wong|2020": ["https://www.frontiersin.org/articles/10.3389/fmars.2020.00700/pdf"],
}
norm = lambda s: re.sub(r"[^a-z0-9 ]", " ", unicodedata.normalize("NFKD", re.sub(r"<[^>]+>", "", s or "")).encode("ascii", "ignore").decode().lower()).split()
DOIS = os.path.join(BASE, "dois.json")          # title -> doi cache, so re-runs cost no searches
CACHE = json.load(open(DOIS)) if os.path.exists(DOIS) else {}
def crossref(title, year, author):
    """Title -> DOI via Crossref (public pool: 1 request/s, 1 at a time; called from the main thread only)."""
    if title in CACHE: return CACHE[title]
    for attempt in range(3):
        time.sleep(1.05)
        try: r = requests.get("https://api.crossref.org/works", params={"query.bibliographic": f"{title} {author}", "rows": 8, "select": "DOI,title,author,issued"}, headers=UA, timeout=25)
        except requests.RequestException: continue
        if r.status_code == 200: break
        time.sleep(float(r.headers.get("Retry-After", 5)))
    else: return None                            # not cached: try again next run
    best, bs = "", 0
    for w in r.json()["message"]["items"]:
        s = difflib.SequenceMatcher(None, " ".join(norm(title)), " ".join(norm((w.get("title") or [""])[0]))).ratio()
        y = ((w.get("issued") or {}).get("date-parts") or [[None]])[0][0] or 0
        aut = " ".join(norm(" ".join(x.get("family", "") for x in w.get("author", []))))
        s2 = s - 0.05 * min(abs(y - year), 6) + (0.15 if " ".join(norm(author)) in aut else 0)
        if s > 0.72 and s2 > bs: best, bs = w["DOI"], s2
    CACHE[title] = best; json.dump(CACHE, open(DOIS, "w"), indent=0, ensure_ascii=False)
    return best
def openalex(doi):
    for attempt in range(3):
        r = requests.get("https://api.openalex.org/works/https://doi.org/" + requests.utils.quote(doi, safe="/"), headers=UA, timeout=25)
        if r.status_code == 200: return r.json()
        if r.status_code == 404: return None
        time.sleep(2 * (attempt + 1))
    raise RuntimeError(f"openalex {r.status_code}")
def grab(u, cap=45):
    """Stream u; give up at once if it is not a PDF, and after `cap` seconds in any case."""
    t0 = time.time()
    with requests.get(u, headers=UA, timeout=(6, 12), stream=True) as r:
        buf = b""
        for c in r.iter_content(65536):
            buf += c
            if len(buf) >= 5 and buf[:5] != b"%PDF-": return r.status_code, None
            if time.time() - t0 > cap: return "too slow", None
        return r.status_code, buf if len(buf) > 30000 else None
def work(line, doi):
    topic, author, year, title = line.split("|"); year = int(year)
    slug = re.sub(r"[^A-Za-z0-9]+", "-", unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode())[:60].strip("-")
    fn = f"{re.sub(r'[^A-Za-z]', '', unicodedata.normalize('NFKD', author).encode('ascii','ignore').decode())}{year}_{slug}.pdf"
    path = os.path.join(OUT, fn); row = dict(topic=topic, author=author, year=year, title=title, file=fn, doi="", url="", status="none", cites="", license="")
    try:
        w = openalex(doi) if doi else None
        if not doi: row["status"] = "doi not found" if doi == "" else "crossref failed"
        urls = list(DIRECT.get(f"{author}|{year}", []))
        if w:
            row["doi"] = w.get("doi") or ""; row["cites"] = w.get("cited_by_count")
            locs = [w.get("best_oa_location")] + (w.get("locations") or [])
            for l in locs:
                if l and (l.get("is_oa") or ((l.get("source") or {}).get("type") == "repository" and l.get("pdf_url"))):
                    row["license"] = row["license"] or (l.get("license") or "")
                    for k in ("pdf_url", "landing_page_url"):
                        if l.get(k) and l[k] not in urls: urls.append(l[k])
        if os.path.exists(path): row["status"] = "ok"; return row
        for u in urls[:6]:
            try:
                code, data = grab(u)
                if data:
                    open(path + ".part", "wb").write(data); os.replace(path + ".part", path); row.update(status="ok", url=u); return row
                row["status"] = f"oa-link-only ({code})"; row["url"] = u
            except Exception as e: row["status"] = f"oa-link-only ({type(e).__name__})"; row["url"] = u
    except Exception as e: row["status"] = f"error {type(e).__name__}: {e}"[:80]
    return row
if __name__ == "__main__" and "--direct" in sys.argv:      # only the institution-hosted copies: no API needed
    def direct(l):
        t, a, y, title = l.split("|"); us = DIRECT.get(f"{a}|{y}")
        if not us: return
        slug = re.sub(r"[^A-Za-z0-9]+", "-", unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode())[:60].strip("-")
        path = os.path.join(OUT, f"{re.sub(r'[^A-Za-z]', '', a)}{y}_{slug}.pdf")
        if os.path.exists(path): return f"have {a} {y}"
        for u in us:
            try: code, data = grab(u)
            except Exception as e: code, data = type(e).__name__, None
            if data: open(path, "wb").write(data); return f"OK {a} {y} {len(data) // 1024} KB {u}"
        return f"-- {a} {y} {code}"
    with ThreadPoolExecutor(8) as ex: print("\n".join(filter(None, ex.map(direct, P.strip().splitlines()))))
    sys.exit()
if __name__ == "__main__":
    man = os.path.join(BASE, "papers-manifest.csv")
    old = {r["file"]: r for r in csv.DictReader(open(man))} if os.path.exists(man) else {}
    rows, futs = [], []
    with ThreadPoolExecutor(10) as ex:           # DOI lookups serial (rate limit), downloads parallel
        topics = next((x[7:].split(",") for x in sys.argv if x.startswith("--only=")), None)   # --only=topic,topic: fetch these, keep the other manifest rows
        for l in P.strip().splitlines():
            t, a, y, title = l.split("|")
            if topics and t not in topics: continue
            futs.append(ex.submit(work, l, crossref(title, int(y), a)))
        rows = [f.result() for f in futs]
    for r in rows:
        if r["status"] == "ok" and not r["url"] and r["file"] in old: r["url"] = old[r["file"]]["url"]
    shown = rows
    if topics: rows = [r for r in csv.DictReader(open(man)) if r["topic"] not in topics] + rows
    with open(man, "w", newline="") as f:
        c = csv.DictWriter(f, fieldnames=list(rows[0])); c.writeheader(); c.writerows(rows)
    print(sum(r["status"] == "ok" for r in shown), "of", len(shown), "downloaded")
    for r in shown:
        if r["status"] != "ok": print(r["topic"], r["author"], r["year"], "|", r["status"], "|", r["doi"], "|", r["url"][:110])
