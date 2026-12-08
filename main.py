import os, psycopg
# URL de conexión a la BD
url = os.getenv("DATABASE_URL")
try:
    # Conexión a la BD
    connection = psycopg.connect(url)
    # Cursor
    cur = connection.cursor()
    print("BD conectada con éxito")
except Exception as e:
    print("Error conectando a la BD:", e)

query = "SELECT id, titulo, genero FROM estudiantes;"
cur.execute(query)
filas = cur.fetchall()
print(filas)

