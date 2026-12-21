import os
import asyncpg
import datetime

PROTOCOL = "postgresql"
USERNAME = "admin"
PASSWORD = "adminadmin"
HOST = os.getenv("DB_HOST", "localhost")
PORT = int(os.getenv("DB_PORT", "5433"))
DATABASE = "database"

POSTGRESQL_URL = f"{PROTOCOL}://{USERNAME}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}"

# create table
async def create_table():
    sql = """
    CREATE TABLE IF NOT EXISTS users (
        id SERIAL PRIMARY KEY,
        username VARCHAR(50) NOT NULL,
        password VARCHAR(50) NOT NULL
    )
    """
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        await conn.execute(sql)
    finally:
        await conn.close()


async def create_user(username, password):
    sql = f"""
    INSERT INTO users
    (username, password)
    VALUES
    ('{username}', '{password}')
    """
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        await conn.execute(sql)
    finally:
        await conn.close()



async def read_user():
    sql = f"""
    SELECT * FROM users
    """
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        result = await conn.fetch(sql)
        print(result)
        return result
    finally:
        await conn.close()


async def update_user(id, username, password):
    sql = f"""
    UPDATE users
    SET username = '{username}', password = '{password}'
    WHERE id = {id}
    """
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        await conn.execute(sql)
    finally:
        await conn.close()


async def delete_user(id):
    sql = f"""
    DELETE FROM users WHERE id = {id}
    """
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        await conn.execute(sql)
    finally:
        await conn.close()

def to_date(value):
    # The database column is a real DATE, so "2027-01-15" must become a date.
    if value is None or value == "":
        return None
    if isinstance(value, datetime.date):
        return value
    return datetime.date.fromisoformat(value)


# create table
async def create_posts_table():
    sql = """
    CREATE TABLE IF NOT EXISTS posts (
        id SERIAL PRIMARY KEY,
        title VARCHAR(100) NOT NULL,
        company VARCHAR(100) NOT NULL,
        location VARCHAR(100) NOT NULL,
        field VARCHAR(50) NOT NULL,
        description TEXT,
        deadline DATE,
        created_at TIMESTAMP DEFAULT NOW()
    )
    """
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        await conn.execute(sql)
    finally:
        await conn.close()


# create
async def create_post(title, company, location, field, description, deadline):
    sql = """
    INSERT INTO posts
    (title, company, location, field, description, deadline)
    VALUES
    ($1, $2, $3, $4, $5, $6)
    """
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        await conn.execute(
            sql, title, company, location, field, description, to_date(deadline)
        )
    finally:
        await conn.close()


# read all, or search by a word
async def read_posts(search=None):
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        if search:
            sql = """
            SELECT * FROM posts
            WHERE title ILIKE $1
               OR company ILIKE $1
               OR location ILIKE $1
               OR field ILIKE $1
               OR description ILIKE $1
            ORDER BY created_at DESC
            """
            result = await conn.fetch(sql, f"%{search}%")
        else:
            sql = """
            SELECT * FROM posts
            ORDER BY created_at DESC
            """
            result = await conn.fetch(sql)
        print(result)
        return result
    finally:
        await conn.close()


# read one
async def read_post(id):
    sql = """
    SELECT * FROM posts WHERE id = $1
    """
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        result = await conn.fetchrow(sql, id)
        print(result)
        return result
    finally:
        await conn.close()


# update
async def update_post(id, title, company, location, field, description, deadline):
    sql = """
    UPDATE posts
    SET title = $1, company = $2, location = $3,
        field = $4, description = $5, deadline = $6
    WHERE id = $7
    """
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        await conn.execute(
            sql, title, company, location, field, description, to_date(deadline), id
        )
    finally:
        await conn.close()


# delete
async def delete_post(id):
    sql = """
    DELETE FROM posts WHERE id = $1
    """
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        await conn.execute(sql, id)
    finally:
        await conn.close()

if __name__ == "__main__":
    import asyncio
    # asyncio.run(create_posts_table())
    # asyncio.run(create_post("Network Engineer Intern", "Example Co.", "Phnom Penh", "Networking", "Help set up and test network equipment.", "2027-01-15"))
    # asyncio.run(create_post("Web Developer Intern", "Sample Tech", "Siem Reap", "Software", "Build pages with Python and FastAPI.", "2027-02-01"))
    # asyncio.run(read_posts())
    # asyncio.run(read_posts("network"))
    # asyncio.run(read_post(1))
    # asyncio.run(update_post(1, "Network Intern", "Example Co.", "Phnom Penh", "Networking", "New description.", "2027-01-20"))
    # asyncio.run(delete_post(2))
    print("success")