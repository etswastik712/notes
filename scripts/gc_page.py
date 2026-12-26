"""Read pages of a library text: python3 -I scripts/gc_page.py PREFIX 3-7 [maxchars] | PREFIX '/regex/' [maxhits]   (PDF page numbers; text from txt/)."""
import sys,re,glob,os
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),"../earth-and-climate/climate/books/circulation-air-sea/txt/"); fs=sorted(glob.glob(T+sys.argv[1]+"*.txt"))
if not fs: sys.exit("no text "+sys.argv[1])
pg=open(fs[0],errors="replace").read().split("\f"); a=sys.argv[2]; m=int(sys.argv[3]) if len(sys.argv)>3 else None
sq=lambda s:re.sub(r"\n\s*\n+","\n",re.sub(r"[ \t]{2,}"," ",s))
if a[0]=="/":
    n=0
    for i,p in enumerate(pg,1):
        for h in re.finditer(a.strip("/"),p,re.I):
            print(f"p{i}:",re.sub(r"\s+"," ",p[max(0,h.start()-120):h.end()+160])); n+=1
            if n>=(m or 25): sys.exit()
else:
    b=[int(x) for x in a.split("-")]; o="".join(f"\n[[p{i}/{len(pg)}]]\n"+sq(pg[i-1]) for i in range(b[0],min(b[-1],len(pg))+1)); print(o[:m or 27000])
