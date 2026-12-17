# TPMS Intelligence

## Sobre o projeto

O TPMS Intelligence é uma aplicação Full Stack desenvolvida como MVP da disciplina de Engenharia de Software para Sistemas Inteligentes.

O projeto tem como objetivo identificar possíveis anomalias em pneus utilizando Machine Learning, a partir de três parâmetros de telemetria:

- Pressão (kPa);
- Temperatura (°C);
- Velocidade (km/h).

O modelo realiza uma classificação binária, retornando uma das seguintes classes:

- **0 — Normal**
- **1 — Anômalo**

## Machine Learning

O modelo foi desenvolvido utilizando o [Tire Monitoring Dataset](https://github.com/kerzeyc/tire-monitoring-dataset), composto por 210.128 registros.

Durante o desenvolvimento, foram avaliados quatro algoritmos de classificação: KNN, Decision Tree, Naive Bayes e SVM.

Foram realizadas etapas de análise exploratória, preparação dos dados, padronização, normalização, validação cruzada, otimização de hiperparâmetros e avaliação de desempenho.

O pipeline selecionado foi exportado utilizando Joblib e integrado ao backend da aplicação.

Todo o processo de treinamento, experimentação e avaliação está documentado no notebook disponível na pasta `notebooks`.

## Tecnologias utilizadas

- **Frontend:** HTML, CSS e JavaScript.
- **Backend:** Python, Flask e Flask-CORS.
- **Machine Learning:** Scikit-Learn, Pandas, NumPy e Joblib.
- **Testes automatizados:** PyTest.
- **Experimentação:** Google Colab.

## Estrutura do projeto

```text
tpms-intelligence/
├── backend/
│   ├── models/
│   ├── routes/
│   ├── services/
│   ├── tests/
│   ├── app.py
│   └── requirements.txt
├── frontend/
│   ├── assets/
│   ├── css/
│   ├── js/
│   └── index.html
├── notebooks/
├── .gitignore
└── README.md
```

## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/leoLUIGY/tpms-intelligence.git
cd tpms-intelligence
```

### 2. Configurar o backend

Acesse a pasta do backend:

```bash
cd backend
```

Crie um ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente virtual no Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Ou no Linux/macOS:

```bash
source .venv/bin/activate
```

Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

Inicie a API:

```bash
python app.py
```

O backend estará disponível em:

http://localhost:5000

### 3. Executar o frontend

Abra um novo terminal na raiz do projeto e execute:

```bash
cd frontend
python -m http.server 5500
```

Acesse a aplicação pelo navegador:

http://localhost:5500

### 4. Utilizar a aplicação

Informe os valores de pressão, temperatura e velocidade e clique em **Realizar análise**.

Os dados serão enviados à API, que utilizará o modelo previamente treinado para retornar a classificação.

Não é necessário executar o notebook ou treinar novamente o modelo para utilizar a aplicação.

## Testes automatizados

Com o ambiente virtual ativo, execute o seguinte comando dentro da pasta `backend`:

```bash
python -m pytest -v
```

Os testes têm como objetivo verificar o desempenho do modelo utilizando dados reservados para avaliação.

## Considerações finais

Este projeto possui finalidade acadêmica e não substitui inspeções físicas ou sistemas certificados de segurança veicular.
