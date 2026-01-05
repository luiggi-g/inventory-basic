import psycopg2


def get_conn():
    return psycopg2.connect(
        host="localhost",
        database="inventory",
        user="postgres",
        password="123456"
    )
