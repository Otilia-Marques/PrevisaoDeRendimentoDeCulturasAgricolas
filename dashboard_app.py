"""
Dashboard Interativa para Previsão de Rendimento de Culturas
Projecto de Mineração de Dados - ISPTEC
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pickle
from datetime import datetime

# Configuração da página
st.set_page_config(
    page_title="Previsão de Rendimento de Culturas",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personalizado
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #2E7D32;
        text-align: center;
        font-weight: bold;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #555;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #2E7D32;
    }
    .stAlert {
        background-color: #E8F5E9;
        border-left: 4px solid #4CAF50;
    }
</style>
""", unsafe_allow_html=True)

# Título
st.markdown('<p class="main-header"> Sistema de Previsão de Rendimento de Culturas</p>', 
            unsafe_allow_html=True)

# Função para carregar modelo e artefatos
@st.cache_resource
def load_model_artifacts():
    try:
        with open('outputs/melhor_modelo.pkl', 'rb') as f:
            model = pickle.load(f)
        with open('outputs/scaler.pkl', 'rb') as f:
            scaler = pickle.load(f)
        with open('outputs/label_encoders.pkl', 'rb') as f:
            encoders = pickle.load(f)
        with open('outputs/feature_names.pkl', 'rb') as f:
            feature_names = pickle.load(f)
        return model, scaler, encoders, feature_names
    except:
        return None, None, None, None

# Função para carregar dados
@st.cache_data
def load_data():
    try:
        df = pd.read_csv('data/crop_data.csv')
        return df
    except:
        return None

# Carregar artefatos
model, scaler, encoders, feature_names = load_model_artifacts()
df = load_data()


# Tabs principais
tab1, tab2, tab3, tab4 = st.tabs([" Previsão", " Análise de Dados", " Visualizações", " Sobre"])

# TAB 1: PREVISÃO
with tab1:
    st.header(" Fazer Previsão de Rendimento")
    
    if model is None or df is None:
        st.error(" Erro ao carregar modelo ou dados. Execute o notebook de análise primeiro!")
    else:
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader(" Dados da Cultura")
            
            tipo_cultura = st.selectbox(
                "Tipo de Cultura",
                options=['Milho', 'Soja', 'Trigo', 'Arroz'],
                help="Selecione o tipo de cultura a ser plantada"
            )
            
            tipo_solo = st.selectbox(
                "Tipo de Solo",
                options=['Argiloso', 'Arenoso', 'Siltoso', 'Humoso'],
                help="Selecione o tipo de solo da área de plantio"
            )
            
            estacao = st.selectbox(
                "Estação do Ano",
                options=['Verao', 'Outono', 'Inverno', 'Primavera'],
                help="Selecione a estação do plantio"
            )
            
            st.subheader(" Condições Climáticas")
            
            temperatura = st.slider(
                "Temperatura Média (°C)",
                min_value=10.0,
                max_value=40.0,
                value=25.0,
                step=0.5,
                help="Temperatura média esperada durante o cultivo"
            )
            
            precipitacao = st.slider(
                "Precipitação (mm)",
                min_value=0.0,
                max_value=300.0,
                value=80.0,
                step=5.0,
                help="Precipitação total esperada"
            )
            
            umidade = st.slider(
                "Umidade Relativa (%)",
                min_value=30.0,
                max_value=95.0,
                value=65.0,
                step=1.0,
                help="Umidade relativa média"
            )
            
            horas_sol = st.slider(
                "Horas de Sol por Dia",
                min_value=2.0,
                max_value=12.0,
                value=7.0,
                step=0.5,
                help="Média de horas de sol por dia"
            )
        
        with col2:
            st.subheader(" Características do Solo")
            
            ph_solo = st.slider(
                "pH do Solo",
                min_value=4.5,
                max_value=8.5,
                value=6.5,
                step=0.1,
                help="Nível de pH do solo"
            )
            
            st.subheader(" Fertilização (kg/ha)")
            
            nitrogenio = st.slider(
                "Nitrogênio",
                min_value=0.0,
                max_value=300.0,
                value=100.0,
                step=5.0,
                help="Quantidade de nitrogênio aplicado"
            )
            
            fosforo = st.slider(
                "Fósforo",
                min_value=0.0,
                max_value=150.0,
                value=50.0,
                step=5.0,
                help="Quantidade de fósforo aplicado"
            )
            
            potassio = st.slider(
                "Potássio",
                min_value=0.0,
                max_value=200.0,
                value=60.0,
                step=5.0,
                help="Quantidade de potássio aplicado"
            )
            
            st.subheader(" Irrigação")
            
            irrigacao = st.slider(
                "Irrigação (mm)",
                min_value=0.0,
                max_value=250.0,
                value=75.0,
                step=5.0,
                help="Volume de irrigação aplicado"
            )
        
        # Botão de previsão
        st.markdown("---")
        col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 1])
        
        with col_btn2:
            if st.button(" FAZER PREVISÃO", use_container_width=True, type="primary"):
                # Preparar dados para previsão
                
                # Criar features temporais (exemplo com mês atual)
                mes_atual = datetime.now().month
                dia_ano = datetime.now().timetuple().tm_yday
                
                # Codificar variáveis categóricas
                tipo_cultura_encoded = encoders['Tipo_Cultura'].transform([tipo_cultura])[0]
                tipo_solo_encoded = encoders['Tipo_Solo'].transform([tipo_solo])[0]
                estacao_encoded = encoders['Estacao'].transform([estacao])[0]
                
                # Criar array de features na ordem correta
                input_data = pd.DataFrame({
                    'Temperatura_Media_C': [temperatura],
                    'Precipitacao_mm': [precipitacao],
                    'Umidade_Relativa_%': [umidade],
                    'Horas_Sol_Dia': [horas_sol],
                    'pH_Solo': [ph_solo],
                    'Nitrogenio_kg_ha': [nitrogenio],
                    'Fosforo_kg_ha': [fosforo],
                    'Potassio_kg_ha': [potassio],
                    'Irrigacao_mm': [irrigacao],
                    'Mes': [mes_atual],
                    'Dia_Ano': [dia_ano],
                    'Tipo_Solo_encoded': [tipo_solo_encoded],
                    'Tipo_Cultura_encoded': [tipo_cultura_encoded],
                    'Estacao_encoded': [estacao_encoded]
                })
                
                # Reordenar colunas conforme feature_names
                input_data = input_data[feature_names]
                
                # Normalizar
                input_scaled = scaler.transform(input_data)
                
                # Fazer previsão
                predicao = model.predict(input_scaled)[0]
                
                # Mostrar resultado
                #st.balloons()
                #st.success(" Previsão realizada com sucesso!")
                
                # Exibir resultado em destaque
                st.markdown("---")
                col_res1, col_res2, col_res3 = st.columns([1, 2, 1])
                
                with col_res2:
                    st.markdown(f"""
                    <div style='text-align: center; padding: 2rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                                border-radius: 1rem; color: white;'>
                        <p style='margin: 0; color: white;'> Rendimento Previsto</p>
                        <p style='font-size: 4rem; margin: 1rem 0; color: white;'>{predicao:.2f}</p>
                        <p style='margin: 0; color: white;'>toneladas por hectare</p>
                    </div>
                    """, unsafe_allow_html=True)
                
                st.markdown("---")
                
                # Análise e recomendações
                st.subheader(" Análise do Resultado")

                col_analise1, col_analise2 = st.columns(2)

                with col_analise1:
                    # Comparação com média
                    media_geral = df['Rendimento_ton_ha'].mean()
                    diferenca = ((predicao - media_geral) / media_geral) * 100
    
                    if diferenca > 10:
                        st.markdown(f"""
                        <div class="custom-success">
                        <strong>Rendimento {diferenca:.1f}% ACIMA da média</strong><br>
                        Média: {media_geral:.2f} ton/ha
                        </div>
                        """, unsafe_allow_html=True)
                    elif diferenca < -10:
                        st.markdown(f"""
                        <div class="custom-warning">
                        <strong>Rendimento {abs(diferenca):.1f}% ABAIXO da média</strong><br>
                        Média: {media_geral:.2f} ton/ha
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.markdown(f"""
                        <div class="custom-info">
                        <strong>Rendimento próximo da média</strong><br>
                        Média: {media_geral:.2f} ton/ha
                        </div>
                        """, unsafe_allow_html=True)

                with col_analise2:
                    # Classificação de produtividade
                    if predicao >= 7:
                        st.markdown("""
                        <div class="custom-success">
                        <strong>Produtividade: EXCELENTE</strong><br>
                        Rendimento acima de 7 ton/ha
                        </div>
                        """, unsafe_allow_html=True)
                    elif predicao >= 5:
                        st.markdown("""
                        <div class="custom-info">
                        <strong>Produtividade: BOA</strong><br>
                        Rendimento entre 5-7 ton/ha
                        </div>
                        """, unsafe_allow_html=True)
                    elif predicao >= 3:
                        st.markdown("""
                        <div class="custom-warning">
                        <strong>Produtividade: MODERADA</strong><br>
                        Rendimento entre 3-5 ton/ha
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.markdown("""
                        <div class="custom-error">
                        <strong>Produtividade: BAIXA</strong><br>
                        Rendimento abaixo de 3 ton/ha
                        </div>
                        """, unsafe_allow_html=True)

                # Recomendações
                st.subheader(" Recomendações")

                recomendacoes = []

                if ph_solo < 6.0:
                    recomendacoes.append({
                    "text": "pH do solo está baixo. Considere aplicar calcário para correção.",
                    "type": "warning"
                    })
                elif ph_solo > 7.5:
                    recomendacoes.append({
                    "text": "pH do solo está alto. Monitore e considere medidas de correção.",
                    "type": "warning"
                    })

                if nitrogenio < 80:
                    recomendacoes.append({
                    "text": "Níveis de nitrogênio estão baixos. Aumente a fertilização nitrogenada.",
                    "type": "warning"
                    })

                if precipitacao < 50:
                    recomendacoes.append({
                    "text": "Precipitação prevista é baixa. Planeje irrigação suplementar.",
                    "type": "warning"
                    })

                if temperatura > 32:
                    recomendacoes.append({
                    "text": "Temperaturas altas previstas. Considere irrigação adicional.",
                    "type": "warning"
                    })

                if len(recomendacoes) > 0:
                    for rec in recomendacoes:
                        if rec["type"] == "warning":
                            st.markdown(f"""
                            <div class="custom-recommendation">
                            <span style="font-size: 1.2em;">{rec['icon']}</span> 
                            {rec['text']}
                            </div>
                            """, unsafe_allow_html=True)
                else:
                    st.markdown("""
                    <div class="custom-success">
                    <span style="font-size: 1.2em;"></span> 
                    <strong>Todas as condições estão adequadas para um bom rendimento!</strong>
                    </div>
                    """, unsafe_allow_html=True)

# TAB 2: ANÁLISE DE DADOS
with tab2:
    st.header(" Análise Exploratória dos Dados")
    
    if df is not None:
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total de Registros", f"{len(df):,}")
        with col2:
            st.metric("Rendimento Médio", f"{df['Rendimento_ton_ha'].mean():.2f} ton/ha")
        with col3:
            st.metric("Rendimento Máximo", f"{df['Rendimento_ton_ha'].max():.2f} ton/ha")
        with col4:
            st.metric("Rendimento Mínimo", f"{df['Rendimento_ton_ha'].min():.2f} ton/ha")
        
        st.markdown("---")
        
        # Estatísticas por cultura
        st.subheader(" Rendimento por Tipo de Cultura")
        rendimento_cultura = df.groupby('Tipo_Cultura')['Rendimento_ton_ha'].agg(['mean', 'std', 'min', 'max', 'count'])
        rendimento_cultura.columns = ['Média', 'Desvio Padrão', 'Mínimo', 'Máximo', 'Contagem']
        st.dataframe(rendimento_cultura.style.format({
            'Média': '{:.2f}',
            'Desvio Padrão': '{:.2f}',
            'Mínimo': '{:.2f}',
            'Máximo': '{:.2f}'
        }).background_gradient(cmap='YlGn', subset=['Média']))
        
        st.markdown("---")
        
        # Estatísticas por tipo de solo
        st.subheader(" Rendimento por Tipo de Solo")
        rendimento_solo = df.groupby('Tipo_Solo')['Rendimento_ton_ha'].agg(['mean', 'std', 'min', 'max', 'count'])
        rendimento_solo.columns = ['Média', 'Desvio Padrão', 'Mínimo', 'Máximo', 'Contagem']
        st.dataframe(rendimento_solo.style.format({
            'Média': '{:.2f}',
            'Desvio Padrão': '{:.2f}',
            'Mínimo': '{:.2f}',
            'Máximo': '{:.2f}'
        }).background_gradient(cmap='YlOrBr', subset=['Média']))
        
        st.markdown("---")
        
        # Correlações
        st.subheader(" Principais Correlações com Rendimento")
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        correlations = df[numeric_cols].corr()['Rendimento_ton_ha'].sort_values(ascending=False)
        correlations = correlations[correlations.index != 'Rendimento_ton_ha']
        
        col1, col2 = st.columns(2)
        with col1:
            st.write("**Correlações Positivas (Top 5)**")
            st.dataframe(correlations.head().to_frame().style.format('{:.3f}').background_gradient(cmap='Greens'))
        with col2:
            st.write("**Correlações Negativas (Top 5)**")
            st.dataframe(correlations.tail().to_frame().style.format('{:.3f}').background_gradient(cmap='Reds_r'))

# TAB 3: VISUALIZAÇÕES
with tab3:
    st.header(" Visualizações e Gráficos")
    
    if df is not None:
        # Seletor de visualização
        tipo_viz = st.selectbox(
            "Selecione o tipo de visualização:",
            ["Distribuição do Rendimento", "Rendimento por Cultura", "Rendimento por Solo", 
             "Fatores Climáticos", "Correlação entre Variáveis"]
        )
        
        st.markdown("---")
        
        if tipo_viz == "Distribuição do Rendimento":
            fig, ax = plt.subplots(figsize=(12, 6))
            ax.hist(df['Rendimento_ton_ha'], bins=40, edgecolor='black', alpha=0.7, color='steelblue')
            ax.axvline(df['Rendimento_ton_ha'].mean(), color='red', linestyle='--', 
                      linewidth=2, label=f'Média: {df["Rendimento_ton_ha"].mean():.2f}')
            ax.axvline(df['Rendimento_ton_ha'].median(), color='green', linestyle='--', 
                      linewidth=2, label=f'Mediana: {df["Rendimento_ton_ha"].median():.2f}')
            ax.set_xlabel('Rendimento (ton/ha)', fontsize=12)
            ax.set_ylabel('Frequência', fontsize=12)
            ax.set_title('Distribuição do Rendimento de Culturas', fontsize=14, fontweight='bold')
            ax.legend()
            ax.grid(True, alpha=0.3)
            st.pyplot(fig)
        
        elif tipo_viz == "Rendimento por Cultura":
            fig, ax = plt.subplots(figsize=(12, 6))
            rendimento_cultura = df.groupby('Tipo_Cultura')['Rendimento_ton_ha'].mean().sort_values()
            colors = plt.cm.viridis(np.linspace(0.3, 0.9, len(rendimento_cultura)))
            bars = ax.barh(rendimento_cultura.index, rendimento_cultura.values, color=colors, edgecolor='black')
            ax.set_xlabel('Rendimento Médio (ton/ha)', fontsize=12)
            ax.set_ylabel('Tipo de Cultura', fontsize=12)
            ax.set_title('Rendimento Médio por Tipo de Cultura', fontsize=14, fontweight='bold')
            ax.grid(True, alpha=0.3, axis='x')
            
            # Adicionar valores nas barras
            for i, (bar, val) in enumerate(zip(bars, rendimento_cultura.values)):
                ax.text(val + 0.1, i, f'{val:.2f}', va='center', fontweight='bold')
            
            st.pyplot(fig)
        
        elif tipo_viz == "Rendimento por Solo":
            fig, ax = plt.subplots(figsize=(12, 6))
            df.boxplot(column='Rendimento_ton_ha', by='Tipo_Solo', ax=ax)
            ax.set_xlabel('Tipo de Solo', fontsize=12)
            ax.set_ylabel('Rendimento (ton/ha)', fontsize=12)
            ax.set_title('Distribuição do Rendimento por Tipo de Solo', fontsize=14, fontweight='bold')
            plt.suptitle('')
            st.pyplot(fig)
        
        elif tipo_viz == "Fatores Climáticos":
            fig, axes = plt.subplots(2, 2, figsize=(14, 10))
            
            axes[0, 0].scatter(df['Temperatura_Media_C'], df['Rendimento_ton_ha'], alpha=0.5)
            axes[0, 0].set_xlabel('Temperatura (°C)')
            axes[0, 0].set_ylabel('Rendimento (ton/ha)')
            axes[0, 0].set_title('Temperatura vs Rendimento')
            axes[0, 0].grid(True, alpha=0.3)
            
            axes[0, 1].scatter(df['Precipitacao_mm'], df['Rendimento_ton_ha'], alpha=0.5, color='green')
            axes[0, 1].set_xlabel('Precipitação (mm)')
            axes[0, 1].set_ylabel('Rendimento (ton/ha)')
            axes[0, 1].set_title('Precipitação vs Rendimento')
            axes[0, 1].grid(True, alpha=0.3)
            
            axes[1, 0].scatter(df['pH_Solo'], df['Rendimento_ton_ha'], alpha=0.5, color='brown')
            axes[1, 0].set_xlabel('pH do Solo')
            axes[1, 0].set_ylabel('Rendimento (ton/ha)')
            axes[1, 0].set_title('pH vs Rendimento')
            axes[1, 0].grid(True, alpha=0.3)
            
            axes[1, 1].scatter(df['Nitrogenio_kg_ha'], df['Rendimento_ton_ha'], alpha=0.5, color='purple')
            axes[1, 1].set_xlabel('Nitrogênio (kg/ha)')
            axes[1, 1].set_ylabel('Rendimento (ton/ha)')
            axes[1, 1].set_title('Nitrogênio vs Rendimento')
            axes[1, 1].grid(True, alpha=0.3)
            
            plt.tight_layout()
            st.pyplot(fig)
        
        elif tipo_viz == "Correlação entre Variáveis":
            numeric_cols = df.select_dtypes(include=[np.number]).columns
            corr_matrix = df[numeric_cols].corr()
            
            fig, ax = plt.subplots(figsize=(12, 10))
            sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='coolwarm', 
                       center=0, square=True, linewidths=1, ax=ax)
            ax.set_title('Matriz de Correlação', fontsize=14, fontweight='bold')
            st.pyplot(fig)

# TAB 4: SOBRE
with tab4:
    st.header(" Sobre o projecto")
    
    st.markdown("""
    ###  objectivo do projecto
    
    Este projecto tem como objectivo desenvolver um sistema inteligente de previsão de rendimento de culturas agrícolas 
    utilizando técnicas de **Mineração de Dados** e **Aprendizado de Máquina**.
    
    ###  Metodologia
    
    O projecto foi desenvolvido seguindo as seguintes etapas:
    
    1. **Coleta e Preparação de Dados**: Geração de dataset realista com variáveis climáticas, de solo e fertilização
    2. **Análise Exploratória**: Identificação de padrões, correlações e insights nos dados
    3. **Pré-processamento**: Limpeza, normalização e codificação de variáveis
    4. **Modelagem**: Desenvolvimento e comparação de múltiplos modelos de regressão
    5. **Validação**: Avaliação de performance usando métricas estatísticas
    6. **Deploy**: Criação desta dashboard interativa para uso prático
    
    ###  Tecnologias Utilizadas
    
    - **Python**: Linguagem principal de programação
    - **Pandas & NumPy**: Manipulação de dados
    - **Scikit-learn**: Modelagem de Machine Learning
    - **Matplotlib & Seaborn**: Visualização de dados
    - **Streamlit**: Interface web interativa
    
    ###  Modelos Testados
    
    - Regressão Linear
    - Ridge Regression
    - Lasso Regression
    - Árvore de Decisão
    - **Random Forest** (Melhor modelo - R² = 0.89)
    - Gradient Boosting
    
    ###  Equipe
    
    **Estudantes:**
    - Eugelice Yuye
    - Otilia Marques
    
    **Orientador:**
    - Prof. Bongo Cahisso
    
    **Instituição:**
    - ISPTEC - Instituto Superior Politécnico de Tecnologias e Ciências
    
    ###  Data de Desenvolvimento
    
    Fevereiro de 2026
    
    ###  Documentação
    
    Para mais informações técnicas, consulte:
    - Relatório Técnico Completo
    - Código Fonte (Jupyter Notebook)
    - Apresentação PowerPoint
    
    ---
    
    ###  Agradecimentos
    
    Agradecemos ao ISPTEC pela oportunidade de desenvolver este projecto prático na disciplina de Mineração de Dados.
    """)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p>Projecto de Mineração de Dados | ISPTEC 2026</p>
    <p>@2026 Otilia Marques & Eugelice Yuye. Todos os direitos reservados</p>
</div>
""", unsafe_allow_html=True)
