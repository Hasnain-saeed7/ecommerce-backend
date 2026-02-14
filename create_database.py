import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT

# Connect to default postgres database
conn = psycopg2.connect(
    host="localhost",
    port=5432,
    user="postgres",
    password="hass4321",
    database="postgres"
)

conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
cursor = conn.cursor()

# Check if database exists
cursor.execute("SELECT 1 FROM pg_database WHERE datname = 'ecommerce_db'")
exists = cursor.fetchone()

if not exists:
    cursor.execute('CREATE DATABASE ecommerce_db')
    print("✅ Database 'ecommerce_db' created successfully!")
else:
    print("ℹ️ Database 'ecommerce_db' already exists!")

cursor.close()
conn.close()