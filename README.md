# Projeto de Análise de Sentimentos com Python

Este projeto realiza uma análise de sentimentos e uma análise exploratória usando dados fictícios de reclamações e e-commerce.  
O pipeline inclui pré-processamento, vetorização, treinamento de modelos, geração de métricas e visualização.

---

## 📁 Estrutura do Projeto

projeto_analise_sentimentos/
│
├── notebook.ipynb              # Notebook principal da análise
├── complaints_ficticio.csv     # Dados brutos fictícios de reclamações
├── complaints_prepared.csv     # Dados tratados
├── ecommerce_ficticio.csv      # Base de e-commerce fictícia
│
├── src/
│   ├── __init__.py
│   ├── preprocess.py           # Funções de limpeza e preparação dos dados
│   ├── sentiment_model.py      # Funções de ML para análise de sentimentos
│   ├── utils.py                # Funções auxiliares
│
├── README.md
└── requirements.txt

---

## 🚀 Como executar o projeto

### 1️⃣ Instale as dependências
```
pip install -r requirements.txt
```

### 2️⃣ Abra o notebook
```
jupyter notebook notebook.ipynb
```

---

## 🤖 Modelos de Machine Learning usados
- Regressão Logística  
- Random Forest  
- XGBoost  

O código está modularizado dentro da pasta `src/`.

---

## 📊 Resultados
O notebook apresenta:
- Limpeza e preparação dos textos  
- Treinamento dos modelos  
- Avaliação de métricas  
- Gráficos de performance  
- Comparação entre modelos  

---

## 🧑‍💻 Autor
**Eduardo Costa**  
Projeto para portfólio em Análise de Dados / Machine Learning.
