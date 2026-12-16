
import time
import statistics
from concurrent.futures import ThreadPoolExecutor

from db_postgres import comprar_ingresso_pg
from db_redis import comprar_ingresso_cache


def executar_requisicao(funcao_compra, evento_id, numero):
    inicio = time.perf_counter()

    resultado = funcao_compra(evento_id, f"Cliente-{numero}")

    fim = time.perf_counter()

    latencia = (fim - inicio) * 1000

    return resultado, latencia


def rodar_teste_carga(total_requisicoes: int, concorrencia: int,
                      funcao_compra, nome_teste: str):

    evento_id = 1

    inicio_total = time.perf_counter()

    with ThreadPoolExecutor(max_workers=concorrencia) as executor:
        resultados = list(
            executor.map(
                lambda numero: executar_requisicao(
                    funcao_compra, evento_id, numero
                ),
                range(total_requisicoes)
            )
        )

    fim_total = time.perf_counter()

    tempo_total = fim_total - inicio_total

    compras_aprovadas = sum(
        1 for resultado, latencia in resultados if resultado
    )

    latencias = [latencia for resultado, latencia in resultados]

    latencia_media = statistics.mean(latencias)

    requisicoes_por_segundo = total_requisicoes / tempo_total

    print(f"\n--- Resultado: {nome_teste} ---")
    print(f"Tempo total: {tempo_total:.2f} segundos")
    print(f"Latência média: {latencia_media:.2f} ms")
    print(f"Requisições por segundo: {requisicoes_por_segundo:.2f}")
    print(f"Compras aprovadas: {compras_aprovadas}")


if __name__ == "__main__":

    rodar_teste_carga(
        total_requisicoes=500,
        concorrencia=50,
        funcao_compra=comprar_ingresso_pg,
        nome_teste="PostgreSQL"
    )

    rodar_teste_carga(
        total_requisicoes=500,
        concorrencia=50,
        funcao_compra=comprar_ingresso_cache,
        nome_teste="Redis"
    )

