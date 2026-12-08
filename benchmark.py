from db_postgres import comprar_ingresso_pg
from db_redis import comprar_ingresso_cache

def rodar_teste_carga(total_requisicoes: int, concorrencia: int):
    # TODO (Participante 3): Disparar threads simultâneas, medir tempo total e latência média (ms)
    pass

if __name__ == "__main__":
    rodar_teste_carga(total_requisicoes=500, concorrencia=50)
