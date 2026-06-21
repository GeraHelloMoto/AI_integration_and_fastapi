import time, json, aiofiles
from pathlib import Path
from fastapi import Request, HTTPException
from app.config import settings

class RateLimiter:
    def __init__(self):
        self.data_dir = Path("data")
        self.data_dir.mkdir(exist_ok=True)
        self.storage_file = self.data_dir / "rate_limit.json"
        self.max_req = settings.RATE_LIMIT_MAX_REQUESTS
        self.window = settings.RATE_LIMIT_WINDOW_SECONDS

    async def _read_store(self) -> dict:
        if not self.storage_file.exists():
            return {}
        async with aiofiles.open(self.storage_file, "r") as f:
            content = await f.read()
            return json.loads(content) if content else {}

    async def _write_store(self, data: dict):
        async with aiofiles.open(self.storage_file, "w") as f:
            await f.write(json.dumps(data))

    async def check(self, request: Request):
        client_ip = request.client.host if request.client else "unknown"
        now = time.time()
        store = await self._read_store()
        timestamps = store.get(client_ip, [])
        timestamps = [t for t in timestamps if now - t < self.window]
        if len(timestamps) >= self.max_req:
            raise HTTPException(status_code=429, detail="Слишком много запросов. Попробуйте позже.")
        timestamps.append(now)
        store[client_ip] = timestamps
        await self._write_store(store)


rate_limiter = RateLimiter()