from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

MODEL_PATH = 'credit_risk_model.pkl'
model = joblib.load(MODEL_PATH)

@app.route('/')
def home():
    return render_template('form.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Coleta os dados do formulário
        data = {
            'person_age': float(request.form['person_age']),
            'person_income': float(request.form['person_income']),
            'person_home_ownership': request.form['person_home_ownership'],
            'person_emp_length': float(request.form['person_emp_length']),
            'loan_intent': request.form['loan_intent'],
            'loan_grade': request.form['loan_grade'],
            'loan_amnt': float(request.form['loan_amnt']),
            'loan_int_rate': float(request.form['loan_int_rate']),
            'loan_percent_income': float(request.form['loan_percent_income']),
            'cb_person_default_on_file': request.form['cb_person_default_on_file'],
            'cb_person_cred_hist_length': float(request.form['cb_person_cred_hist_length'])
        }

        df = pd.DataFrame([data])

        # Predição e probabilidade
        prediction = model.predict(df)[0]

        # Probabilidade (classe 1 = fraude)
        if hasattr(model, "predict_proba"):
            if prediction == 1:
                proba = model.predict_proba(df)[0][1] * 100
            else:
                proba = model.predict_proba(df)[0][0] * 100
        else:
            proba = None

        if prediction == 1:
            result = f"🚨 Risco de fraude detectado!"
        else:
            result = f"✅ Sem risco de fraude"

        if proba is not None:
            result += f"<br>🔹 Probabilidade estimada: {proba:.2f}%"

        return render_template('form.html', result=result)

    except Exception as e:
        return render_template('form.html', result=f"Erro: {str(e)}")

if __name__ == '__main__':
    app.run(debug=True)
