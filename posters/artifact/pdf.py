"""Czech Christmas sheet, front and back, as a two-page vector PDF: pdf.py [output.pdf]"""
import asyncio,pathlib,sys
from playwright.async_api import async_playwright as P
H=pathlib.Path(__file__).resolve().parent; OUT=sys.argv[1] if len(sys.argv)>1 else str(H.parent/"out/vanocni-plakat-cs-oboustranny.pdf")
async def main():
    async with P() as p:
        b=await p.chromium.launch(); g=await b.new_page(viewport=dict(width=1400,height=1300)); g.on("pageerror",lambda e:print("ERR",e))
        await g.goto((H/"plakatovna.html").as_uri())
        print(await g.evaluate("""async()=>{const ex=expand(),two=[ex.find(e=>e.page.kind==="xmas"&&e.page.lang==="cs"),ex.find(e=>e.page.kind==="xback")];
          const els=two.map(e=>{const d=document.createElement("div");d.className="poster";paintPoster(d,e);return d});
          [...document.body.children].forEach(c=>c.style.setProperty("display","none","important"));document.body.append(...els);document.body.style.cssText="margin:0;padding:0;display:block;background:#fff";
          const s=document.createElement("style");s.textContent="@page{size:210mm 297mm;margin:0}*{-webkit-print-color-adjust:exact;print-color-adjust:exact}.poster{break-after:page;box-shadow:none!important}.poster:last-child{break-after:auto}";document.head.append(s);
          await Promise.all([...document.images].map(i=>i.decode()));
          const bad=[];document.querySelectorAll(".k .c").forEach(c=>{const C=c.getBoundingClientRect(),t=c.querySelector(".t"),T=t.getBoundingClientRect(),h=c.querySelector("h2");
            if(T.bottom>C.bottom-3||h.scrollWidth>h.clientWidth+1) bad.push(h.textContent+" "+(C.bottom-T.bottom).toFixed(0))});
          return {cards:document.querySelectorAll(".k .c").length,overflow:bad}}"""))
        await g.pdf(path=OUT,prefer_css_page_size=True,print_background=True); await b.close(); print(OUT,pathlib.Path(OUT).stat().st_size//1024,"KB")
asyncio.run(main())
