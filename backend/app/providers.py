import os, httpx
BASE="https://api.sportmonks.com/v3/football"
class SportmonksClient:
    # Enable only after confirming PSL coverage, fields and commercial usage rights.
    def __init__(self):
        self.token=os.getenv("SPORTMONKS_API_TOKEN")
        if not self.token: raise RuntimeError("SPORTMONKS_API_TOKEN is not configured")
    async def get(self,path,params=None):
        q=dict(params or {});q["api_token"]=self.token
        async with httpx.AsyncClient(timeout=30) as client:
            r=await client.get(f"{BASE}/{path.lstrip('/')}",params=q);r.raise_for_status();return r.json()
