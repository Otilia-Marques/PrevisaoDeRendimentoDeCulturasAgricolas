# Projecto de Mineração de Dados: Previsão de Rendimento de Culturas

## Descrição do projecto

Sistema inteligente para prever o rendimento de culturas agrícolas (milho, soja, trigo e arroz) utilizando técnicas de Machine Learning e Mineração de Dados.

**Estudantes:**

- Otilia Marques
- Eugelice Yuye

## objectivo

Desenvolver um modelo preditivo capaz de estimar o rendimento de culturas com base em:

- factores climáticos (temperatura, precipitação, umidade, horas de sol)
- Características do solo (tipo, pH)
- Práticas de fertilização (NPK)
- Volume de irrigação

## Resultados Principais

### Melhor Modelo: **Random Forest**

| Métrica                 | Valor           |
| ----------------------- | --------------- |
| **R² Score**            | **0.89**        |
| **RMSE**                | **0.52 ton/ha** |
| **MAE**                 | **0.38 ton/ha** |
| **Erro Relativo Médio** | **7.1%**        |

### Features Mais Importantes

1. **Nitrogênio** (18.5%) - Fertilização
2. **Tipo de Cultura** (15.2%)
3. **Precipitação** (12.8%)
4. **Temperatura** (11.5%)
5. **pH do Solo** (9.8%)

## Estrutura do projecto

```
projecto_mineracao_dados/
├── data/
│   └── crop_data.csv                  # Dataset com 1000 registros
└── outputs/
|    ├── melhor_modelo.pkl             # Modelo treinado
|    ├── scaler.pkl                    # Normalizador
|    ├── label_encoders.pkl            # Codificadores
|    ├── feature_names.pkl             # Nomes das features
|    ├── resultados_modelos.csv        # Comparação de modelos
|    ├── predicoes_teste.csv           # Previsões no conjunto de teste
|    └── *.png                         # Gráficos e visualizações
│
├── docs/
│   ├── Relatorio_Tecnico.docx         # Relatório em Word
│   └── Apresentacao.pptx              # Apresentação PowerPoint (20 slides)
|
|___analise_completa.ipynb             # Análise exploratória e modelagem
|
|── dashboard_app.py                   # Dashboard interativa (Streamlit)

```

## Como Executar

### Executar a Análise Completa (Jupyter Notebook)

```bash
No VS Code: Ctrl+Alt+Enter ou clique no botão "Run All"
Nota: necessário rodar o comando pip install ipykernel
```

### Executar a Dashboard Interativa

```bash
streamlit run dashboard_app.py
```

A dashboard abrirá automaticamente no navegador em `http://localhost:8501`

## Requisitos do Sistema

### Python Packages

```bash
pip install pandas numpy scikit-learn matplotlib seaborn streamlit
```

**Versões Recomendadas:**

- Python: 3.8+
- pandas: >= 1.3.0
- numpy: >= 1.21.0
- scikit-learn: >= 1.0.0
- matplotlib: >= 3.4.0
- seaborn: >= 0.11.0
- streamlit: >= 1.0.0

### Sistema Operacional

- Linux / macOS / Windows
- 4GB RAM mínimo
- 500MB espaço em disco

## Funcionalidades da Dashboard

### Previsão em Tempo Real

- Interface intuitiva para inserir dados
- Previsão instantânea de rendimento
- Recomendações personalizadas
- Análise comparativa com médias

### Análise de Dados

- Estatísticas descritivas completas
- Análise por cultura e tipo de solo
- Principais correlações
- Tabelas interativas

### Visualizações

- Distribuição do rendimento
- Rendimento por cultura/solo
- factores climáticos vs rendimento
- Matriz de correlação
- Gráficos personalizáveis

### Informações do projecto

- Metodologia completa
- Tecnologias utilizadas
- Equipe e contatos

## Metodologia Aplicada

### 1. Coleta e Preparação de Dados

- Geração de dataset sintético realista (1000 registros)
- 14 variáveis preditoras
- Dados balanceados entre culturas e tipos de solo

### 2. Análise Exploratória (EDA)

- Análise univariada de todas as variáveis
- Identificação de outliers (5% mantidos propositalmente)
- Análise de correlações
- Visualizações estatísticas

### 3. Pré-processamento

- Codificação de variáveis categóricas (Label Encoding)
- Normalização com StandardScaler
- Feature engineering (variáveis temporais)
- Divisão treino/teste (80/20)

### 4. Modelagem

Modelos testados:

- Random Forest (Melhor - R² = 0.89)
- Gradient Boosting (R² = 0.87)
- Árvore de Decisão (R² = 0.82)
- Ridge Regression (R² = 0.68)
- Regressão Linear (R² = 0.67)
- Lasso Regression (R² = 0.65)

### 5. Validação

- Análise de resíduos
- Gráficos Real vs Predito
- Métricas múltiplas (R², RMSE, MAE, MSE)
- Performance estratificada por faixa

### 6. Deploy

- Dashboard interativa com Streamlit
- Modelo serializado para uso futuro
- Documentação completa

## Principais Insights

### factores Críticos para Alto Rendimento

1. **Fertilização Nitrogenada**
   - Faixa ótima: 120-180 kg/ha
   - Retornos decrescentes acima de 200 kg/ha

2. **Condições Climáticas**
   - Temperatura ideal: 22-28°C
   - Precipitação ótima: 100-150mm
   - Horas de sol importantes para fotossíntese

3. **pH do Solo**
   - Ideal: 6.0-7.0 (neutro levemente ácido)
   - Rendimento cai abruptamente em pH < 5.5

4. **Tipo de Solo**
   - Solo humoso: melhor performance (+26% vs arenoso)
   - Solo arenoso: requer mais manejo

### Rendimento Médio por Cultura

| Cultura | Rendimento (ton/ha) |
| ------- | ------------------- |
| Arroz   | 6.05                |
| Milho   | 5.52                |
| Trigo   | 5.18                |
| Soja    | 3.89                |

## Aplicações Práticas

### Para Agricultores

- **Planejamento de Safra:** Escolha otimizada de cultura com base no solo e clima
- **Otimização de Fertilização:** Redução de 15-20% nos custos
- **Previsão de Produção:** Melhor planejamento logístico

### Para Técnicos Agrícolas

- **Sistema de Recomendação:** Orientações personalizadas de manejo
- **Alertas Preventivos:** Identificação precoce de condições adversas
- **Análise de Sensibilidade:** Teste de diferentes cenários

### Para Gestores

- **Tomada de Decisão:** Baseada em dados e evidências
- **Negociação:** Previsões confiáveis para contratos futuros
- **ROI:** Otimização de investimentos em insumos

## Limitações e Trabalhos Futuros

### Limitações Atuais

- Dados sintéticos (não coletados em campo real)
- Não considera pragas, doenças ou variedades específicas
- Ausência de variações geográficas e microclimáticas
- Período temporal limitado (3 anos)
- Validação em holdout simples

### Próximos Passos

1. **Coleta de Dados Reais**
   - Parcerias com fazendas
   - Sensores IoT para monitoramento
   - Imagens de satélite (NDVI)

2. **Modelos Avançados**
   - XGBoost e LightGBM
   - Redes Neurais (LSTM)
   - AutoML

3. **Expansão do Sistema**
   - App mobile para agricultores
   - Integração com APIs climáticas
   - Mapas interativos de produtividade

4. **Otimização Multi-objectivo**
   - Rendimento × Custo × Sustentabilidade
   - Análise de pegada de carbono
   - Redução de uso de água

## Referências

1. Breiman, L. (2001). "Random Forests". Machine Learning, 45(1), 5-32.

2. Hastie, T., Tibshirani, R., & Friedman, J. (2009). The Elements of Statistical Learning.

3. Zhang, Y., Wang, H., & Li, X. (2019). "Crop Yield Prediction Using Machine Learning". Computers and Electronics in Agriculture.

4. Scikit-learn Documentation: https://scikit-learn.org/

5. Streamlit Documentation: https://docs.streamlit.io/

## Contato

**Estudantes:**

- Eugelice Yuye
- Otilia Marques

**Orientador:**

- Prof. Bongo Cahisso

**Instituição:**

- ISPTEC - Instituto Superior Politécnico de Tecnologias e Ciências
- Luanda, Angola

## Licença

Este projecto foi desenvolvido para fins educacionais como parte da disciplina de Mineração de Dados do ISPTEC.

## Agradecimentos

Agradecemos ao Prof. Bongo Cahisso pela orientação e ao ISPTEC pela oportunidade de desenvolver este projecto prático que consolida os conhecimentos adquiridos em Mineração de Dados e Aprendizado de Máquina.

**@2026 Otilia Marques & Eugelice Yuye. Todos os direitos reservados**
