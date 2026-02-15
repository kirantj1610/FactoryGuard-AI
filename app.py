from flask import Flask, request, jsonify
import pandas as pd
import joblib
import shap

app = Flask(__name__)

# Load trained model and feature list
model = joblib.load("model/xgboost_model.pkl")
feature_names = joblib.load("model/feature_names.pkl")

explainer = shap.TreeExplainer(model)

# ---------------- HOME ROUTE ----------------
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "FactoryGuard AI is running",
        "endpoint": "/predict",
        "method": "POST"
    })

# ---------------- PREDICTION ROUTE ----------------
@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.json

        # Create full feature frame
        input_df = pd.DataFrame(columns=feature_names)
        input_df.loc[0] = 0

        # Fill provided sensor values
        for key, value in data.items():
            input_df.loc[0, key] = value

        # Prediction
        prob = model.predict_proba(input_df)[0][1]

        # SHAP explanation
        shap_values = explainer.shap_values(input_df)

        top_features = input_df.columns[
            abs(shap_values[0]).argsort()[-3:]
        ].tolist()

        return jsonify({
            "failure_probability": round(float(prob), 4),
            "top_risk_factors": top_features
        })

    except Exception as e:
        return jsonify({"error": str(e)})


# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True)
