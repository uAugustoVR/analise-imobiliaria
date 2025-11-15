# 🏡 Análise Imobiliária — Data Cleaning & Business Insights

Este projeto realiza a **limpeza, tratamento, enriquecimento e análise exploratória** de dados imobiliários, com o objetivo de gerar insights acionáveis para equipes de negócio, marketing e gestão de imóveis.

## 🚀 Funcionalidades

- Limpeza de dados brutos (remoção de nulos, inconsistências e padronizações)
- Análise estatística e criação de métricas
- Criação de colunas derivadas, incluindo:
  - `valor_por_mes`
  - `valor_por_ano`
  - `possui_suite`
  - `descricao`
- Filtros importantes para tomada de decisão:
  - Aptos com 1 quarto e aluguel < R$1200  
  - Aptos com 2+ quartos, aluguel < R$3000 e área > 70 m²
- Exportação de dados tratados
- Visualizações com gráficos
- Notebook organizado e comentado

---

## 🛠️ Tecnologias Utilizadas

- Python 3.10  
- Pandas  
- NumPy  
- Matplotlib  
- Jupyter Notebook  
- python-dotenv  

---

## 📁 Estrutura do Projeto

```
analise-imobiliaria/
├── data/
│   ├── raw/               # Dados brutos
│   └── cleaned/           # Dados tratados
│
├── notebooks/
│   └── analysis.ipynb     # Notebook principal da análise
│
├── src/
│   └── utils.py           # Funções auxiliares
│
├── .env                   # Caminhos dos arquivos (não versionado)
├── requirements.txt
└── README.md
```

---

## ⚙️ Como Executar o Projeto

### 1️⃣ Clone o repositório

```bash
git clone https://github.com/uAugustoVR/analise-imobiliaria.git
cd analise-imobiliaria
```

### 2️⃣ (Opcional) Crie e ative um ambiente virtual

```bash
python -m venv .venv
```

- **Windows**
  ```bash
  venv\Scripts\activate
  ```
- **Linux/macOS**
  ```bash
  source venv/bin/activate
  ```

### 3️⃣ Instale as dependências

```bash
pip install -r requirements.txt
```

### 4️⃣ Configure um arquivo `.env`

Crie um arquivo chamado `.env` com:

```
raw_data_path=../data/raw
cleaned_data_path=../data/cleaned
```

### 5️⃣ Execute o Notebook

```bash
jupyter notebook
```

Abra:

```
notebooks/analysis.ipynb
```

---

## 📊 Exemplos de Insights

- Distribuição por tipo de imóvel  
- Valores médios de aluguel  
- Frequência de imóveis com suíte  
- Filtros por perfil desejado  
- Descrições de imóveis geradas automaticamente  

---

## 🤝 Contribuição

Contribuições são bem-vindas!  
Abra uma *issue* ou envie um *pull request* seguindo as boas práticas de desenvolvimento.

---

## 📄 Licença

Projeto de estudo — **sem licença definida por enquanto**.

---
