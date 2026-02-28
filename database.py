import psycopg2
import pandas as pd
from contextlib import contextmanager

# Configuração direta do banco
DB_CONFIG = {
    "host": "localhost",
    "port": "1987",
    "database": "Consultas_Psicologia",
    "user": "postgres",
    "password": "Educacao@2025"
}

class DatabaseManager:
    def __init__(self):
        self.config = DB_CONFIG

    def get_connection(self):
        """Retorna uma conexão com o banco"""
        return psycopg2.connect(**self.config)

    @contextmanager
    def connect(self):
        """Gerenciador de contexto para conexão"""
        conn = None
        try:
            conn = self.get_connection()
            yield conn
        finally:
            if conn:
                conn.close()

    def execute_query(self, query, params=None):
        """Executa query e retorna DataFrame"""
        with self.connect() as conn:
            return pd.read_sql(query, conn, params=params)

    def execute_insert(self, query, params):
        """Executa INSERT e faz commit"""
        with self.connect() as conn:
            cur = conn.cursor()
            cur.execute(query, params)
            conn.commit()

    def init_tables(self):
        """Inicializa as tabelas do banco"""
        with self.connect() as conn:
            cur = conn.cursor()

            # Tabela pacientes
            cur.execute("""
                CREATE TABLE IF NOT EXISTS pacientes (
                    id SERIAL PRIMARY KEY,
                    nome_completo VARCHAR(100) NOT NULL,
                    telefone VARCHAR(20) NOT NULL,
                    email VARCHAR(100),
                    data_nascimento DATE,
                    profissao VARCHAR(50),
                    como_chegou VARCHAR(50),
                    queixa_principal TEXT NOT NULL,
                    medicacoes_atuais TEXT,
                    observacoes_iniciais TEXT,
                    ativo BOOLEAN DEFAULT TRUE,
                    data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)

            # Tabela consultas
            cur.execute("""
                CREATE TABLE IF NOT EXISTS consultas (
                    id SERIAL PRIMARY KEY,
                    paciente_id INTEGER REFERENCES pacientes(id),
                    data_consulta TIMESTAMP NOT NULL,
                    primeira_consulta BOOLEAN DEFAULT TRUE,
                    valor_consulta DECIMAL(10,2) DEFAULT 0,
                    status VARCHAR(20) DEFAULT 'agendada' 
                        CHECK (status IN ('agendada', 'realizada', 'cancelada', 'falta')),
                    observacoes_tecnicas TEXT,
                    pagamento_realizado BOOLEAN DEFAULT FALSE,
                    forma_pagamento VARCHAR(50),
                    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)

            conn.commit()
            print("✅ Tabelas verificadas/criadas com sucesso!")
