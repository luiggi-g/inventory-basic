from db import get_conn


def create_product(name: str, quantity: int, price: float) -> tuple:
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO products (name, quantity, price)
                VALUES (%s, %s, %s)
                RETURNING id, name, quantity, price, created_at;
                """,
                (name, quantity, price),
            )
            row = cur.fetchone()
            conn.commit()
            return row
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def list_products() -> list[tuple]:
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT id, name, quantity, price, created_at
                FROM products
                ORDER BY id DESC;
                """
            )
            return cur.fetchall()

    finally:
        conn.close()
