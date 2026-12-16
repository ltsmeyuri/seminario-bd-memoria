from __future__ import annotations
import redis
from db_postgres import consultar_evento_pg


def get_redis_conn() -> redis.Redis:
    return redis.Redis(host="localhost", port=6379, db=0, decode_responses=True)


def consultar_evento_redis(evento_id: int) -> dict | None:
    r = get_redis_conn()
    dados = r.hgetall(f"evento:{evento_id}")
    if not dados:
        return None  # Cache Miss

    return {
        "id": int(dados["id"]),
        "nome": dados["nome"],
        "preco": float(dados["preco"]),
        "estoque": int(dados["estoque"]),
    }


def salvar_evento_redis(evento: dict, ttl_segundos: int = 300) -> None:
    r = get_redis_conn()
    chave = f"evento:{evento['id']}"
    r.hset(
        chave,
        mapping={
            "id": evento["id"],
            "nome": evento["nome"],
            "preco": evento["preco"],
            "estoque": evento["estoque"],
        },
    )
    r.expire(chave, ttl_segundos)


def invalidar_evento_redis(evento_id: int) -> None:
    r = get_redis_conn()
    r.delete(f"evento:{evento_id}")


def comprar_ingresso_cache(evento_id: int, comprador: str) -> bool:
    r = get_redis_conn()
    chave_evento = f"evento:{evento_id}"

    # 1. Cache-Aside: se o evento não estiver na RAM, busca no PostgreSQL e carrega no Redis
    if not r.exists(chave_evento):
        evento = consultar_evento_pg(evento_id)
        if not evento:
            return False
        salvar_evento_redis(evento)

    # 2. Decremento atômico na RAM (garante consistência sem lock de disco nas 50 threads)
    novo_estoque = r.hincrby(chave_evento, "estoque", -1)
    if novo_estoque < 0:
        r.hincrby(chave_evento, "estoque", 1)  # Desfaz se o estoque já havia zerado
        return False

    # 3. Registra o ingresso comprado em memória para posterior persistência (Write-Behind)
    r.rpush(f"ingressos:{evento_id}", comprador)
    return True
