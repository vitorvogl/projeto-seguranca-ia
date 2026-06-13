import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import IsolationForest
import os

# Configurações
DIRETORIO_PROJETO = r"C:\Users\vitor\OneDrive\Documents\Faculdade\PROJETO VITOR"
ARQUIVO_LOGS = os.path.join(DIRETORIO_PROJETO, "acessos_api.csv")

def detectar_anomalias():
    # 1. Carregar os dados
    if not os.path.exists(ARQUIVO_LOGS):
        print("Erro: Arquivo de logs não encontrado!")
        return
    
    df = pd.read_csv(ARQUIVO_LOGS)
    print("Dados carregados com sucesso. Iniciando análise de IA...")

    # 2. Selecionar características para a IA (Tempo de Resposta e Tamanho da Requisição)
    X = df[['tempo_resposta_ms', 'tamanho_requisicao_kb']]

    # 3. Configurar e Treinar o Isolation Forest
    # contamination=0.05 significa que esperamos que ~5% dos dados sejam anomalias
    modelo = IsolationForest(n_estimators=100, contamination=0.05, random_state=42)
    df['anomalia'] = modelo.fit_predict(X)

    # O scikit-learn retorna -1 para anomalias e 1 para dados normais
    df['resultado'] = df['anomalia'].map({1: 'Normal', -1: 'Ataque Detectado'})

    # 4. Exibir Resultados
    total_ataques = len(df[df['anomalia'] == -1])
    print(f"\n--- RELATÓRIO DE SEGURANÇA (IA) ---")
    print(f"Total de acessos analisados: {len(df)}")
    print(f"Potenciais ataques bloqueados: {total_ataques}")
    print(f"-----------------------------------\n")

    # 5. Criar o Dashboard (Visualização)
    plt.figure(figsize=(10, 6))
    
    # Plotar pontos normais
    normal = df[df['anomalia'] == 1]
    plt.scatter(normal['tempo_resposta_ms'], normal['tamanho_requisicao_kb'], 
                c='blue', label='Tráfego Normal', alpha=0.5)

    # Plotar anomalias (Ataques)
    ataques = df[df['anomalia'] == -1]
    plt.scatter(ataques['tempo_resposta_ms'], ataques['tamanho_requisicao_kb'], 
                c='red', label='Ataque Detectado', edgecolors='black')

    plt.title('Dashboard de Monitoramento de APIs - Detecção por IA (SBDIA)')
    plt.xlabel('Tempo de Resposta (ms)')
    plt.ylabel('Tamanho da Requisição (KB)')
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.7)
    
    # Salvar a imagem do dashboard para o relatório
    caminho_grafico = os.path.join(DIRETORIO_PROJETO, "dashboard_ia.png")
    plt.savefig(caminho_grafico)
    print(f"Dashboard gerado e salvo em: {caminho_grafico}")
    
    # Mostrar o gráfico (isso abrirá uma janela se você tiver interface gráfica)
    print("Exibindo dashboard...")
    plt.show()

if __name__ == "__main__":
    detectar_anomalias()
