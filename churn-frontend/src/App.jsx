import { useState } from "react";
import "./App.css";

function App() {
  const [form, setForm] = useState({
    tenure: 0,
    MonthlyCharges: 0,
    TotalCharges: 0,
    Contract_One_year: 0,
    Contract_Two_year: 0,
    TechSupport_Yes: 0,
    InternetService_Fiber_optic: 0,
  });

  const [result, setResult] = useState(null);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setForm({ ...form, [name]: Number(value) });
  };

  const handleCheck = (e) => {
    setForm({ ...form, [e.target.name]: e.target.checked ? 1 : 0 });
  };

  const predict = async () => {
    const res = await fetch("http://127.0.0.1:8000/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(form),
    });
    const data = await res.json();
    setResult(data);
  };

  const getEmoji = () => {
    if (!result) return "";
    if (result.risk_level === "High") return "🚨😟";
    if (result.risk_level === "Medium") return "⚠️😐";
    return "✅😊";
  };

  return (
    <div className="container">
      <div className="card">
        <h2>📉 Customer Churn Prediction</h2>

        <input
          type="number"
          name="tenure"
          placeholder="📆 Tenure (months)"
          onChange={handleChange}
        />

        <input
          type="number"
          name="MonthlyCharges"
          placeholder="💰 Monthly Charges"
          onChange={handleChange}
        />

        <input
          type="number"
          name="TotalCharges"
          placeholder="💳 Total Charges"
          onChange={handleChange}
        />

        <div className="checkbox-group">
          <label className="checkbox">
            <input type="checkbox" name="Contract_One_year" onChange={handleCheck} />
            One Year Contract
          </label>

          <label className="checkbox">
            <input type="checkbox" name="Contract_Two_year" onChange={handleCheck} />
            Two Year Contract
          </label>

          <label className="checkbox">
            <input type="checkbox" name="TechSupport_Yes" onChange={handleCheck} />
            Tech Support
          </label>

          <label className="checkbox">
            <input
              type="checkbox"
              name="InternetService_Fiber_optic"
              onChange={handleCheck}
            />
            Fiber Optic Internet
          </label>
        </div>

        <button onClick={predict}>🔮 Predict Churn</button>

        {result && (
          <div
            className={`result ${
              result.risk_level === "High"
                ? "high"
                : result.risk_level === "Medium"
                ? "medium"
                : "low"
            }`}
          >
            <h3>{getEmoji()} Prediction Result</h3>
            <p>📊 <b>Churn Probability:</b> {result.churn_probability}</p>
            <p>🧠 <b>Risk Level:</b> {result.risk_level}</p>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
