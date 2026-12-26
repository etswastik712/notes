"""Write the readable library index of the Global Circulation sub-vault from the files on disk and papers-manifest.csv.   .venv/bin/python -I scripts/gc_library_note.py"""
import csv, os, glob, collections
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); B = R + "/earth-and-climate/climate/books/circulation-air-sea"; rel = "earth-and-climate/climate/books/circulation-air-sea"
rows = list(csv.DictReader(open(B + "/papers-manifest.csv"))); disk = {os.path.basename(p): p for p in glob.glob(B + "/papers/*.pdf")}
bykey = collections.defaultdict(list)
for f in disk: bykey[f.split("_")[0]].append(f)
ink = lambda u: u.replace("<", "%3C").replace(">", "%3E").replace("(", "%28").replace(")", "%29").replace(" ", "%20")
have, openl, none = [], [], []; used = set()
for r in rows:
    f = r["file"] if r["file"] in disk else next((x for x in bykey.get(r["author"] + r["year"], []) if x not in used), None)
    if f: used.add(f); have.append((r, f))
    elif r["url"]: openl.append(r)
    else: none.append(r)
def line(r): return f"- {r['author']} {r['year']}, {r['title']}" + (f" · [DOI]({ink(r['doi'])})" if r["doi"] else " · *DOI not found*")
o = ["---", "title: Global Circulation - Library", "aliases: [GC library, Air-sea library]", "subject: climate", "subvault: global-circulation", "type: reference", "by: [paper, book]", "status: draft", "tags: [subject/climate, subvault/global-circulation, type/reference, status/draft]", "---",
     "# Global Circulation: Library", "", "[[Global Circulation - Course Map|Course Map]]", "", f"Files live in `{rel}/`, which is not uploaded to GitHub. \"Saved\" means the file is on this computer; it does **not** mean it has been read. What was read for a chapter is listed in that chapter's Provenance.", ""]
for name, title in (("textbooks", "Textbooks"), ("lectures", "Lecture notes"), ("reports", "Reports")):
    fs = sorted(glob.glob(f"{B}/{name}/*.pdf")); o += [f"## {title} ({len(fs)} files)"] + [f"- [[{rel}/{name}/{os.path.basename(f)}|{os.path.basename(f)[:-4].replace('_', ' ')}]]" for f in fs] + [""]
o += ["## Books still missing", "Free, but the site did not serve them to a script. Open the link in a browser and save the PDF into `textbooks/`.",
      "- Liss & Johnson (eds.) 2014, *Ocean-Atmosphere Interactions of Gases and Particles* (open access; only chapter 4, on particles, is saved) · [Springer](https://link.springer.com/book/10.1007/978-3-642-25643-1)",
      "",
      "Only on sale or in a library: Vallis, *Atmospheric and Oceanic Fluid Dynamics*; Gill, *Atmosphere–Ocean Dynamics*; Xie, *Coupled Atmosphere-Ocean Dynamics*; Pedlosky, *Geophysical Fluid Dynamics*; Csanady, *Air–Sea Interaction: Laws and Mechanisms*.", "",
      "## Books already in the climate folder", "In `earth-and-climate/climate/books/`:"] + [f"- [[earth-and-climate/climate/books/{f}|{t}]]" for f, t in (("Atmospheric Science - An Introductory Surv - John M. Wallace.pdf", "Wallace and Hobbs, Atmospheric Science"), ("Geostrophic_motion_Marshall_and_Plumb.pdf", "Marshall and Plumb, chapter on geostrophic motion"), ("Large-scale_patterns_Hartmann.pdf", "Hartmann, Large-scale patterns"), ("Dynamical_theory_of_Monsoon_Webster.pdf", "Webster, Dynamical theory of the monsoon")) if os.path.exists(f"{R}/earth-and-climate/climate/books/{f}")] + [""]
o += [f"## Papers saved ({len(disk)})"] + [f"- [[{rel}/papers/{f}|{r['author']} {r['year']}]], {r['title']}" + (f" · [DOI]({ink(r['doi'])})" if r["doi"] else "") for r, f in sorted(have, key=lambda q: (q[0]["topic"], q[0]["year"]))]
o += [f"- [[{rel}/papers/{f}|{f[:-4].replace('_', ', ').replace('-', ' ')}]]" for f in sorted(set(disk) - used)] + [""]
o += [f"## Open copy listed, but the site refuses automatic downloads ({len(openl)})", "Open the link in a browser and save the PDF into `papers/`."] + [line(r).split(" · ")[0] + f" · [open copy]({ink(r['url'])})" for r in openl] + [""]
o += [f"## No free copy found ({len(none)})", "Try the institute library."] + [line(r) for r in none] + [""]
w = sorted(os.path.splitext(os.path.basename(p))[0] for p in glob.glob(B + "/wiki/*") if not p.endswith(".csv")); o += [f"## Wikipedia articles saved ({len(w)})", "Text only, CC BY-SA; for orientation, not cited as evidence in chapters.", "", " · ".join(x.replace("_", " ") for x in w), ""]
p = R + "/01-Climate/Global Circulation and Air-Sea Interaction/Global Circulation - Library.md"; open(p, "w").write("\n".join(o)); print("saved", len(disk), "matched", len(have), "| open link", len(openl), "| none", len(none), "| wiki", len(w))
