import os
import asyncpg
from task_db.config_bd import DB_CONFIG

_pool: asyncpg.Pool | None = None


async def init_pool() -> asyncpg.Pool:
    global _pool
    if _pool is None:
        min_size = int(os.getenv("DB_POOL_MIN_SIZE") or 2)
        max_size = int(os.getenv("DB_POOL_MAX_SIZE") or 10)
        _pool = await asyncpg.create_pool(
            **DB_CONFIG,
            min_size=min_size,
            max_size=max_size,
            command_timeout=30.0,
        )
    return _pool


async def get_pool() -> asyncpg.Pool:
    if _pool is None:
        return await init_pool()
    return _pool


async def close_pool() -> None:
    global _pool
    if _pool is not None:
        await _pool.close()
        _pool = None
