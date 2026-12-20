"""Christmas sheet, front and back, as a vector PDF: pdf.py output.pdf [lang ...|all] (default cs)"""
import asyncio,pathlib,sys
from playwright.async_api import async_playwright as P
H=pathlib.Path(__file__).resolve().parent; OUT=sys.argv[1] if len(sys.argv)>1 else str(H.parent/"out/vanocni-plakat-cs-oboustranny.pdf"); LANGS=sys.argv[2:] or ["cs"]
async def main():
    async with P() as p:
        b=await p.chromium.launch(); g=await b.new_page(viewport=dict(width=1400,height=1300)); g.on("pageerror",lambda e:print("ERR",e))
        await g.goto((H/"plakatovna.html").as_uri()); await g.click("[data-a=xlangs]")
        for r in await g.evaluate("""async langs=>{const ex=expand(),ls=langs[0]==="all"?duoLangs(ex):langs;
          const els=duoPages(ex,ls).map(e=>{const d=document.createElement("div");d.className="poster";paintPoster(d,e);return d});
          [...document.body.children].forEach(c=>c.style.setProperty("display","none","important"));document.body.append(...els);document.body.style.cssText="margin:0;padding:0;display:block;background:#fff";
          const s=document.createElement("style");s.textContent="@page{size:210mm 297mm;margin:0}*{-webkit-print-color-adjust:exact;print-color-adjust:exact}.poster{break-after:page;box-shadow:none!important}.poster:last-child{break-after:auto}";document.head.append(s);
          await Promise.all([...document.images].map(i=>i.decode()));
          return [...document.querySelectorAll("div.k")].map(k=>{const bad=[],pt=[];
            k.querySelectorAll(".c").forEach(c=>{const C=c.getBoundingClientRect(),T=c.querySelector(".t").getBoundingClientRect(),h=c.querySelector("h2");pt.push(parseFloat(c.querySelector("ul").style.fontSize));
              if(T.bottom>C.bottom-2||h.scrollWidth>h.clientWidth+1) bad.push(h.textContent+" "+(C.bottom-T.bottom).toFixed(0))});
            const H=k.querySelector(".hd").getBoundingClientRect(),R=e=>{const r=document.createRange();r.selectNodeContents(e);return r.getBoundingClientRect()},t=R(k.querySelector(".hd b")),l=k.querySelector(".lg").getBoundingClientRect(),s=R(k.querySelector(".hd p"));
            if(t.right>l.left-4) bad.push("title over legend"); if(l.right>H.right-8) bad.push("legend too wide"); if(s.bottom>H.bottom||s.right>H.right-8) bad.push("subtitle"); if(l.bottom>s.top+1) bad.push("legend over subtitle");
            return k.lang+" cards "+k.querySelectorAll(".c").length+" pt "+Math.min(...pt)+"-"+Math.max(...pt)+" overflow "+JSON.stringify(bad)})}""",LANGS): print(r)
        await g.pdf(path=OUT,prefer_css_page_size=True,print_background=True); await b.close(); print(OUT,pathlib.Path(OUT).stat().st_size//1024,"KB")
asyncio.run(main())
