import pandas as pd
import os
from sklearn.ensemble import IsolationForest

# Configurações
DIRETORIO_PROJETO = r"C:\Users\vitor\OneDrive\Documents\Faculdade\PROJETO VITOR"
ARQUIVO_LOGS = os.path.join(DIRETORIO_PROJETO, "acessos_api.csv")
ARQUIVO_BLOQUEIO = os.path.join(DIRETORIO_PROJETO, "firewall_rules.txt")

def automatizar_resposta():
    # 1. Carregar dados
    df = pd.read_csv(ARQUIVO_LOGS)
    X = df[['tempo_resposta_ms', 'tamanho_requisicao_kb']]

    # 2. Rodar a detecção novamente para pegar os IPs
    modelo = IsolationForest(n_estimators=100, contamination=0.05, random_state=42)
    df['anomalia'] = modelo.fit_predict(X)

    # 3. Filtrar apenas os IPs que a IA marcou como Ataque (-1)
    ips_maliciosos = df[df['anomalia'] == -1]['ip'].unique()

    # 4. Simular a ação do SOAR (Automação)
    print(f"Iniciando protocolo de resposta automática (SOAR)...")
    print(f"Identificados {len(ips_maliciosos)} endereços IP maliciosos.")

    with open(ARQUIVO_BLOQUEIO, "w") as f:
        f.write("# REGRAS DE BLOQUEIO AUTOMATICO - GERADO POR IA (SBDIA)\n")
        f.write(f"# Data: {pd.Timestamp.now()}\n\n")
        for ip in ips_maliciosos:
            f.write(f"DENY FROM {ip} # Motivo: Comportamento anômalo detectado\n")

    print(f"\n[SUCESSO] Firewall atualizado!")
    print(f"As regras de bloqueio foram salvas em: {ARQUIVO_BLOQUEIO}")
    print("\nResumo da Automação:")
    print("- Detecção: Isolation Forest (Scikit-Learn)")
    print("- Resposta: Bloqueio de IP em tempo real")
    print("- Status: Protegido")

if __name__ == "__main__":
    automatizar_resposta()
