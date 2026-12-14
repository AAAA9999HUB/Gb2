import asyncpg

PROTOCOL = "postgresql"
USER = "admin"
PASSWORD = "adminadmin"
HOST = "localhost"
PORT = 5432
DATABASE = "database"

POSTGRES_URL = f"{PROTOCOL}://{USER}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}"

#create table 
async def create_table(name):
    sql = f"""
    CREATE TABLE IF NOT EXISTS {name} (
        id SERIAL PRIMARY KEY
    );
    """
    conn = await asyncpg.connect(POSTGRES_URL)
    await conn.execute(sql)
    await conn.close()


if __name__ == "__main__":
    import asyncio
    asyncio.run(asyncpg.connect(POSTGRES_URL))
    
    print(" success")