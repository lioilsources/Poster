"""Packs back.json (three features per app) and assets/back/<slug>.jpg into back-data.json for the Christmas back sheet."""
import json,base64,pathlib
from PIL import Image
H=pathlib.Path(__file__).parent; A=H.parent/"assets/back"; out={}
for slug,f in json.load(open(H/"back.json")).items():
    p=A/f"{slug}.jpg"; w,h=Image.open(p).size
    out[slug]=dict(f=f,land=w>h,shot="data:image/jpeg;base64,"+base64.b64encode(p.read_bytes()).decode())
(H/"back-data.json").write_text(json.dumps(out,ensure_ascii=False,separators=(",",":")))
print(len(out),(H/"back-data.json").stat().st_size//1024,"KB")
