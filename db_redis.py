import redis
from db_postgres import get_pg_conn, consultar_evento_pg

r = redis.Redis(host="localhost", port=6379, db=0, decode_responses=True)

def consultar_evento_cache(evento_id: int) -> dict:
    # TODO (Participante 1 - Yuri): Tentar GET no Redis; se Cache Miss, buscar no PG e guardar com TTL
    pass

def comprar_ingresso_cache(evento_id: int, comprador: str) -> bool:
    # TODO (Participante 1 - Yuri): Abater estoque atômico no Redis (DECR) e registar venda
    pass

def atualizar_evento_pg(evento_id: int, novo_preco: float) -> None:
    # TODO (Participante 1 - Yuri): Atualizar no PostgreSQL e invalidar chave no Redis (DEL)
    pass
