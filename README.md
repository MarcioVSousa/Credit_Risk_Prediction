# 💳 Credit Risk Prediction — Machine Learning + Flask App

## 📌 Sobre o Projeto

Este projeto tem como objetivo **prever o risco de inadimplência (fraude)** em solicitações de crédito, com base em variáveis socioeconômicas e financeiras de clientes.
O modelo de Machine Learning foi treinado utilizando o dataset **Credit Risk Dataset** disponível no Kaggle, e a aplicação Flask serve como uma interface simples para realizar previsões com o modelo treinado.

---

## 🧠 Estrutura do Projeto

```
📦 Credit-Risk-Prediction
├── 📁 App
│   ├── 📁 templates
│   │   └── 🌐 form.html              # Interface web (formulário para input de dados)
│   ├── 🐍 App.py                     # Aplicação Flask que integra o modelo treinado
│   └── 📄 credit_risk_model.pkl      # Modelo treinado e salvo após o GridSearchCV
│
├── 📁 DataSet
│   └── 📄 credit_risk_dataset.csv    # Dataset original (retirado do Kaggle)
│
└── 📄 Credit_Risk_Analysis.ipynb     # Notebook com análise exploratória, pré-processamento e tuning
```

---

## 🧩 Componentes Principais

### 🧮 **Notebook – Credit_Risk_Analysis.ipynb**

No notebook foram realizadas as seguintes etapas:

* Análise exploratória dos dados (EDA)
* Limpeza e tratamento de valores inconsistentes
* Engenharia de atributos
* Construção de pipelines com diferentes modelos
* Validação cruzada (Cross-Validation)
* Otimização de hiperparâmetros via **GridSearchCV**
* Exportação do melhor modelo para deploy (`credit_risk_model.pkl`)

---

### ⚙️ **Aplicação Flask – App.py**

A aplicação Flask carrega o modelo treinado e fornece uma interface simples para entrada dos seguintes campos:

| Campo                        | Descrição                                     |
| :--------------------------- | :-------------------------------------------- |
| `person_age`                 | Idade do cliente                              |
| `person_income`              | Renda anual do cliente                        |
| `person_home_ownership`      | Tipo de propriedade (ex: rent, own, mortgage) |
| `person_emp_length`          | Tempo de emprego (anos)                       |
| `loan_intent`                | Finalidade do empréstimo                      |
| `loan_grade`                 | Classificação de risco do empréstimo          |
| `loan_amnt`                  | Valor solicitado                              |
| `loan_int_rate`              | Taxa de juros                                 |
| `loan_percent_income`        | Percentual da renda comprometido              |
| `cb_person_default_on_file`  | Histórico de inadimplência                    |
| `cb_person_cred_hist_length` | Tempo de histórico de crédito                 |

A previsão é exibida diretamente na página após o envio do formulário:

* **0 → Não fraude / Sem risco**
* **1 → Fraude / Alto risco**

---

## 📸 Visual da Aplicação

A aplicação Flask possui uma interface simples baseada em HTML e Bootstrap, semelhante ao exemplo abaixo:

<p align="center">
  <img src="https://github.com/MarcioVSousa/Credit_Risk_Prediction/blob/main/Assets/form_example.png" width="600px" alt="Formulário Flask de previsão de risco de crédito">
</p>

*(Adicione uma captura de tela do seu formulário `form.html` no diretório `/App/templates` e substitua o link acima por ela.)*

---

## 🔗 Endpoint da API (JSON)

Além da interface web, o modelo também pode ser acessado via API usando requisições `POST`.

**Exemplo de requisição:**

```bash
POST http://127.0.0.1:5000/predict
Content-Type: application/json
```

**Corpo da requisição:**

```json
{
  "person_age": 35,
  "person_income": 55000,
  "person_home_ownership": "rent",
  "person_emp_length": 5,
  "loan_intent": "education",
  "loan_grade": "B",
  "loan_amnt": 12000,
  "loan_int_rate": 10.5,
  "loan_percent_income": 0.25,
  "cb_person_default_on_file": "N",
  "cb_person_cred_hist_length": 10
}
```

**Resposta esperada:**

```json
{
  "prediction": 0,
  "probability": 12.45
}
```

*(onde `prediction = 0` indica baixo risco de inadimplência e `probability` representa a chance percentual de fraude).*

---

## 🚀 Como Executar Localmente

### 🔧 Pré-requisitos

* Python 3.8+
* Pip (gerenciador de pacotes)
* Bibliotecas: Flask, scikit-learn, joblib, pandas, numpy

### 📦 Instalação

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/Credit-Risk-Prediction.git
cd Credit-Risk-Prediction/App

# Crie e ative um ambiente virtual (opcional, mas recomendado)
python -m venv venv
source venv/bin/activate       # (Linux/macOS)
venv\Scripts\activate          # (Windows)

# Instale as dependências
pip install -r requirements.txt
```

### ▶️ Execução

```bash
python App.py
```

Acesse no navegador:
👉 **[http://127.0.0.1:5000](http://127.0.0.1:5000)**

---

## 📊 Dataset

* **Nome:** [Credit Risk Dataset – Kaggle](https://www.kaggle.com/datasets/laotse/credit-risk-dataset)
* **Tamanho:** ~32 mil registros
* **Target:** `loan_status` → 0 (não inadimplente) | 1 (inadimplente)

---

## 🧠 Tecnologias Utilizadas

* **Python 3.11**
* **Flask**
* **Pandas / NumPy**
* **scikit-learn**
* **Joblib**
* **HTML / Bootstrap (interface)**

---

## 🏁 Resultados

O modelo final foi um **Random Forest Classifier**, otimizado com **GridSearchCV** e avaliado com **F1-Score**.

- **Acurácia**: 0.934
- **Precisão**: 0.967
- **Recall**: 0.723
- **F1-score**: 0.827

**Obs.**: Embora o recall obtido não seja o desejável, acredito que o problema seria resolvido se aplicar uma técnica de under-sampling (visto que apenas a tática de estratificar a divisão dos dados não conseguiu dar conta do recado).

---

## ✍️ Autor

**Márcio Vinícius Moura de Sousa**
📧 [marcio.sousamvm@gmail.com](mailto:marcio.sousamvm@gmail.com)
💼 [LinkedIn](https://www.linkedin.com/in/marcio-sousa-8285b5230/)
