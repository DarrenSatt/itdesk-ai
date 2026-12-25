from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine


def make_engine(url: str | None) -> AsyncEngine | None:
    if not url:
        return None
    return create_async_engine(url, pool_pre_ping=True, echo=False, hide_parameters=True)


async def check_database(engine: AsyncEngine) -> bool:
    async with engine.connect() as connection:
        result = await connection.execute(text("SELECT 1"))
        return bool(result.scalar_one() == 1)
