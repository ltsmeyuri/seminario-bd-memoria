CREATE TABLE eventos (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    preco NUMERIC(10, 2) NOT NULL,
    estoque INT NOT NULL
);

CREATE TABLE ingressos (
    id SERIAL PRIMARY KEY,
    evento_id INT REFERENCES eventos(id),
    comprador VARCHAR(100) NOT NULL,
    criado_em TIMESTAMP DEFAULT NOW()
);

INSERT INTO eventos (nome, preco, estoque) VALUES ('Show Rock 2026', 150.00, 1000);
