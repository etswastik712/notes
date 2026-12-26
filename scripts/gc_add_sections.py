"""Insert drafted sections (@@ GCnn / @sec title / @prov part | source) before 'Reading the papers' or 'Map of this chapter', and problems (Q:/A:) before Provenance.
Usage: python3 scripts/gc_add_sections.py SECTIONS.md... --problems Q.md [--apply].  Skips a section whose title is already in the chapter, so it can be run again."""
import sys,re,glob,os
R=os.path.abspath(os.path.join(os.path.dirname(__file__),"..")); D=R+"/01-Climate/Global Circulation and Air-Sea Interaction"; ap="--apply" in sys.argv
ROM=["","I","II","III","IV","V","VI","VII","VIII","IX","X"]; a=[x for x in sys.argv[1:] if x!="--apply"]; pb=None
if "--problems" in a: i=a.index("--problems"); pb=a[i+1]; a=a[:i]+a[i+2:]
def blocks(p): 
    t=open(p).read(); return {m[0]:m[1] for m in re.findall(r"^@@ (GC\d\d)\n(.*?)(?=^@@ |\Z)",t,re.S|re.M)}
new={}; 
for f in a:
    for k,v in blocks(f).items(): new[k]=new.get(k,"")+v
Q=blocks(pb) if pb else {}; tot=0
for k in sorted(set(new)|set(Q)):
    p=glob.glob(f"{D}/{k} *.md")[0]; s=s0=open(p).read(); prov=[]; n=len(re.findall(r"^## Going deeper ",s,re.M))
    for m in re.finditer(r"^@sec (.*?)\n(.*?)(?=^@sec |^@prov |\Z)",new.get(k,""),re.S|re.M):
        ti,body=m[1].strip(),m[2].strip()
        if ti in s: continue
        n+=1; sec=f"## Going deeper {ROM[n]} · {ti}\n{body}\n\n"
        i=s.find("\n## Reading the papers"); i=i if i>0 else s.index("\n## Map of this chapter"); s=s[:i+1]+sec+s[i+1:]
    for m in re.finditer(r"^@prov (.*?) \| (.*)$",new.get(k,""),re.M):
        row=f"| {m[1]} | {m[2]} |"
        if row not in s: prov.append(row)
    if prov:
        i=s.index("\n## Provenance"); L=s[i:].split("\n"); j=max(x for x,l in enumerate(L) if l.startswith("|")); L[j+1:j+1]=prov; s=s[:i]+"\n".join(L)
    qa=re.findall(r"^Q: (.*?)\nA: (.*?)(?=\nQ: |\Z)",Q.get(k,"").strip(),re.S|re.M)
    if qa and "### Problems on the book sections" not in s:
        t="### Problems on the book sections\n"+"".join(f"{i+1}. {q}\n" for i,(q,_) in enumerate(qa))+"\n> [!example]- Solutions\n"+"\n>\n".join(f"> **{i+1}.** {x}" for i,(_,x) in enumerate(qa))+"\n\n"
        i=s.index("\n## Provenance"); s=s[:i+1]+t+s[i+1:]
    w=len(s.split())-len(s0.split()); tot+=w; print(k,"+%d words -> %d"%(w,len(s.split())), "removed lines:",len([l for l in s0.split("\n") if l and l not in s]))
    if ap: open(p,"w").write(s)
print("total +",tot,"(applied)" if ap else "(dry run)")
