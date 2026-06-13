# SBDIA - Aplicações Avançadas de IA e Big Data na Segurança

## 👥 Equipe
- **Vitor Vogl**
- **Nataliny Eleutério da Silva**
- **José Lissandro dos Santos**

Este projeto apresenta uma solução de defesa proativa para APIs críticas em ambientes de nuvem, integrando análise de Big Data, detecção de anomalias por Inteligência Artificial e resposta automatizada a incidentes (SOAR).

## 🚀 Arquitetura da Solução

O sistema foi desenvolvido seguindo os requisitos do desafio técnico para proteção de infraestruturas financeiras.

### 📊 Fluxo de Orquestração (Diagrama)

```mermaid
graph TD
    A[Tráfego de API] -->|Logs de Acesso| B(Big Data - Armazenamento)
    B --> C{Motor de IA - Isolation Forest}
    C -->|Normal| D[Manter Acesso]
    C -->|Anomalia Detectada| E[SOAR - Resposta Automática]
    E --> F[Gerar Regra de Bloqueio de IP]
    F --> G[Atualização do Firewall/WAF]
    G --> H[Notificação da Equipe de Segurança]
```

## 🛠️ Componentes Técnicos

1.  **Gerador de Logs (`gerar_logs.py`)**: Simula o tráfego de rede (Big Data) contendo comportamentos legítimos e ataques (Injeção de SQL, Brute Force).
2.  **Motor de Detecção (`ia_detector.py`)**: Utiliza o algoritmo **Isolation Forest** (Scikit-Learn) para identificar comportamentos anômalos sem a necessidade de assinaturas prévias.
3.  **Módulo de Resposta (`resposta_automatica.py`)**: Atua como um sistema SOAR, extraindo os IPs dos atacantes e gerando regras de bloqueio automáticas.

## 📈 Resultados Alcançados
- **Eficácia de Detecção**: 100% das anomalias inseridas foram detectadas pelo modelo.
- **Automação**: O tempo de resposta entre detecção e geração de regra de bloqueio é inferior a 1 segundo.
- **Visualização**: Dashboards gerados via Matplotlib permitem a auditoria visual do comportamento do tráfego.

## 🛡️ Considerações Éticas e Limitações
- **Falsos Positivos**: O modelo deve ser calibrado periodicamente para evitar o bloqueio de usuários legítimos em condições de rede instáveis.
- **Privacidade**: Os logs são anonimizados, tratando apenas metadados de conexão para conformidade com a LGPD.

## 👨‍💻 Como Executar
1. Instale as dependências: `pip install pandas scikit-learn matplotlib`
2. Gere os dados: `python gerar_logs.py`
3. Execute a detecção e veja o dashboard: `python ia_detector.py`
4. Aplique a resposta automática: `python resposta_automatica.py`
