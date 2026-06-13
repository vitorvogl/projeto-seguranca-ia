import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

# Configurações do simulador
NUM_REGISTROS = 1000
DIRETORIO_PROJETO = r"C:\Users\vitor\OneDrive\Documents\Faculdade\PROJETO VITOR"
ARQUIVO_LOGS = os.path.join(DIRETORIO_PROJETO, "acessos_api.csv")

def gerar_dados_seguranca():
    np.random.seed(42)
    
    # Gerando timestamps sequenciais
    inicio = datetime.now() - timedelta(days=1)
    timestamps = [inicio + timedelta(minutes=i) for i in range(NUM_REGISTROS)]
    
    # 1. Tráfego Normal (95%)
    # Tempo de resposta entre 50ms e 200ms
    tempo_normal = np.random.normal(120, 30, NUM_REGISTROS)
    # Tamanho da requisição entre 1KB e 5KB
    tamanho_normal = np.random.normal(3, 0.8, NUM_REGISTROS)
    
    # 2. Inserindo Anomalias (5%) - Simulando Ataques
    # Ex: Ataque de negação de serviço ou extração de dados
    indices_ataque = np.random.choice(range(NUM_REGISTROS), size=50, replace=False)
    
    for i in indices_ataque:
        # Picos de tempo de resposta (API lenta por sobrecarga)
        tempo_normal[i] = np.random.uniform(800, 2000) 
        # Tamanhos exagerados (Tentativa de Buffer Overflow ou Upload Malicioso)
        tamanho_normal[i] = np.random.uniform(15, 50)

    df = pd.DataFrame({
        'timestamp': timestamps,
        'ip': [f"192.168.1.{np.random.randint(1, 255)}" for _ in range(NUM_REGISTROS)],
        'tempo_resposta_ms': tempo_normal.round(2),
        'tamanho_requisicao_kb': tamanho_normal.round(2)
    })
    
    # Salva o arquivo
    df.to_csv(ARQUIVO_LOGS, index=False)
    print(f"Sucesso! Arquivo de logs gerado em: {ARQUIVO_LOGS}")
    print(f"Total de registros: {len(df)} (sendo ~50 anomalias inseridas)")

if __name__ == "__main__":
    gerar_dados_seguranca()
