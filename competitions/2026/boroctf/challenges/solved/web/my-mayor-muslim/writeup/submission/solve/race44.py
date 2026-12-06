import asyncio, httpx, random
BASE="https://ed25472fd89a.boroctf.com"
H={"User-Agent":"Mozilla/5.0"}
async def climb(c,gt,target):
    await c.post("/api/reset",cookies={"gt":gt},headers=H); s=0
    while s<target:
        await asyncio.sleep(1.55)
        r=(await c.post("/api/shoot",cookies={"gt":gt},headers=H)).json()
        if r.get("rigged"): await c.post("/api/reset",cookies={"gt":gt},headers=H); s=0; continue
        s=r["score"]
    return s
async def main():
    found=None
    for trial in range(8):
        async with httpx.AsyncClient(base_url=BASE,http2=True,timeout=20,headers=H) as c:
            gt=f"r44_{random.randint(0,10**9)}_{trial}"
            s=await climb(c,gt,44)        # sit at 44
            await asyncio.sleep(2.0)
            res=await asyncio.gather(*[c.post("/api/shoot",cookies={"gt":gt}) for _ in range(50)])
            js=[r.json() for r in res]
            scores=sorted({j.get("score") for j in js})
            flags=[j for j in js if j.get("flag")]
            anom=[j for j in js if j.get("score") and (j["score"]%2==1 or j["score"]>44)]
            st=(await c.get("/api/state",cookies={"gt":gt})).json()["score"]
            print(f"trial{trial}: at44 burst scores={scores} final={st} flags={flags} anom={anom}",flush=True)
            if flags: found=flags[0]["flag"]; break
            # if final landed odd or 43/45, try a finishing shoot
            if st in (43,45) or (st and st%2==1):
                await asyncio.sleep(2)
                r=(await c.post("/api/shoot",cookies={"gt":gt})).json()
                print("  finish->",r,flush=True)
                if r.get("flag"): found=r["flag"]; break
    print("FOUND:",found)
asyncio.run(main())
