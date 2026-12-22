import asyncio

import core.models  # noqa: F401 - registers every table on Base.metadata
from core.database import Base, engine


async def init_db() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


asyncio.run(init_db())
