from __future__ import annotations
import psycopg2


def get_pg_conn():
    return psycopg2.connect(host="localhost", port=5432, dbname="ingressos_db", user="yuri")


def consultar_evento_pg(evento_id: int) -> dict | None:
    conn = get_pg_conn()
    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT id, nome, preco, estoque FROM eventos WHERE id = %s",
                    (evento_id,),
                )
                row = cur.fetchone()
                if not row:
                    return None
                return {
                    "id": row[0],
                    "nome": row[1],
                    "preco": float(row[2]),
                    "estoque": row[3],
                }
    finally:
        conn.close()


def comprar_ingresso_pg(evento_id: int, comprador: str) -> bool:
    conn = get_pg_conn()
    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT estoque FROM eventos WHERE id = %s FOR UPDATE",
                    (evento_id,),
                )
                row = cur.fetchone()
                if not row or row[0] <= 0:
                    conn.rollback()
                    return False

                cur.execute(
                    "UPDATE eventos SET estoque = estoque - 1 WHERE id = %s AND estoque > 0",
                    (evento_id,),
                )
                if cur.rowcount == 0:
                    conn.rollback()
                    return False

                cur.execute(
                    "INSERT INTO ingressos (evento_id, comprador) VALUES (%s, %s)",
                    (evento_id, comprador),
                )
                conn.commit()
                return True
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()