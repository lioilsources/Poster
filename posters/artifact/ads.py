"""Google Ads images from the Christmas front: ads.py [lang ...] (default cs pt-BR vi) -> out/ads/ad-<lang>-{square,landscape}.png"""
import asyncio,pathlib,sys,json,base64
from playwright.async_api import async_playwright as P
H=pathlib.Path(__file__).resolve().parent; OUT=H.parent/"out/ads"; LANGS=sys.argv[1:] or ["cs","pt-BR","vi"]
SIZES={"square":(1200,1200),"landscape":(1200,628)}
async def main():
    OUT.mkdir(parents=True,exist_ok=True)
    async with P() as p:
        b=await p.chromium.launch(); g=await b.new_page(viewport=dict(width=1400,height=1300),device_scale_factor=3); g.on("pageerror",lambda e:print("ERR",e))
        await g.goto((H/"plakatovna.html").as_uri()); await g.click("[data-a=xlangs]")
        for l in LANGS:
            # front without any text: tree, snow and gifts only
            t=await g.evaluate("""async l=>{const ex=expand(),e=duoPages(ex,[l])[0];document.getElementById("adart")?.remove();
              const d=document.createElement("div");d.className="poster";d.id="adart";paintPoster(d,e);
              [...document.body.children].forEach(c=>c.style.setProperty("display","none","important"));document.body.append(d);document.body.style.cssText="margin:0;padding:0;display:block";
              d.style.boxShadow="none";await Promise.all([...d.querySelectorAll("img")].map(i=>i.decode()));
              const x=d.querySelector(".x"),T=s=>(x.querySelector(s)||{}).innerText||"";
              const r={title:T("h1"),price:T(".tag i"),text:T(".tag span").replace(/\\s+/g," ").replace(/(2027).*/,"$1"),off:T(".off")};
              x.querySelectorAll("h1,.off,.note,.tag,.ft,.qr").forEach(n=>n.style.visibility="hidden");return r}""",l)
            art=OUT/f".art-{l}.png"; await g.locator("#adart").screenshot(path=str(art))
            for k,(w,h) in SIZES.items():
                q=await b.new_page(viewport=dict(width=w,height=h)); sq=k=="square"
                # art is A4 portrait; tree+gifts sit in its right and lower part
                img=f"background:#0F2A1B url('data:image/png;base64,{base64.b64encode(art.read_bytes()).decode()}') no-repeat;" + ("background-size:1150px auto;background-position:60px -205px;" if sq else "background-size:610px auto;background-position:600px -112px;")
                L="left:70px;width:620px" if sq else "left:56px;width:560px"
                await q.set_content(f"""<html><body style="margin:0"><div style="position:relative;width:{w}px;height:{h}px;overflow:hidden;{img}font-family:-apple-system,'Helvetica Neue',Arial,sans-serif;color:#fff">
                  <div style="position:absolute;top:0;bottom:0;left:{60 if sq else 600}px;width:{70 if sq else 50}px;background:linear-gradient(to right,#0F2A1B,rgba(15,42,27,0))"></div>
                  <div style="position:absolute;{L};top:{70 if sq else 60}px">
                    <div style="font-weight:800;font-size:{92 if sq else 70}px;line-height:1.02;letter-spacing:-1px">{t['title']}</div>
                    <div style="margin-top:{36 if sq else 26}px;display:inline-block;background:#C8323C;border-radius:22px;padding:{26 if sq else 20}px {34 if sq else 28}px">
                      <div style="font-weight:700;font-size:{40 if sq else 32}px">Ol1n Pass</div>
                      <div style="font-weight:800;font-size:{104 if sq else 80}px;line-height:1.05;white-space:nowrap">{t['price']}</div>
                      <div style="font-weight:600;font-size:{30 if sq else 28}px;margin-top:6px;white-space:nowrap">{t['text']}</div></div></div></div></body></html>""")
                await q.screenshot(path=str(OUT/f"ad-{l}-{k}.png")); await q.close()
            print(l,json.dumps(t,ensure_ascii=False))
        await b.close()
asyncio.run(main())
