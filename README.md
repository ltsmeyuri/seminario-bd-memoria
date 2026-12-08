# Seminário: Banco de Dados em Memória (PostgreSQL + Redis)

Demonstração prática do padrão **Cache-Aside (Lazy Loading)** num sistema de venda de ingressos sob alta concorrência.

## Estrutura do Projeto
- schema.sql: Criação das tabelas eventos e ingressos e dados iniciais.
- db_postgres.py: Operações diretas no disco (PostgreSQL - baseline).
- db_redis.py: Camada em memória DRAM (Redis - Cache-Aside e baixa atómica de estoque).
- benchmark.py: Teste de carga concorrente comparando os dois cenários.

## Como Configurar Localmente
1. Criar ambiente virtual: python3 -m venv venv
2. Ativar: source venv/bin/activate
3. Instalar dependências: pip install -r requirements.txt
