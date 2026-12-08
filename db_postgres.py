import psycopg2

def get_pg_conn():
    return psycopg2.connect(host="localhost", port=5432, dbname="ingressos_db", user="yuri")

def consultar_evento_pg(evento_id: int) -> dict:
    # TODO (Participante 2): Consultar evento direto no PostgreSQL
    pass

def comprar_ingresso_pg(evento_id: int, comprador: str) -> bool:
    # TODO (Participante 2): Verificar estoque, fazer UPDATE em eventos e INSERT em ingressos no disco
    pass
