# 🔧 Predictive Maintenance for Data Center Inverters — Hedil Acheche

This project simulates predictive maintenance for power inverters in a data center, using deep learning (LSTM) to estimate the Remaining Useful Life (RUL) of components.

---

## 🧠 Problem Statement

Power inverters in data centers are prone to overheating and component wear. Predicting their failure ahead of time helps avoid costly downtime. This project trains an LSTM model using simulated sensor data.

---

## ⚙️ Technologies

- Python (Pandas, NumPy, Scikit-learn)
- Keras / TensorFlow (LSTM Model)
- Streamlit (User dashboard)
- FastAPI (Prediction API)
- Docker + Docker Compose
- GitHub Actions (CI/CD)

---

## 📊 Features

✅ Simulated sensor data for temperature, voltage, cycles  
✅ LSTM model for Remaining Useful Life (RUL)  
✅ Streamlit interface to upload data and view predictions  
✅ FastAPI for real-time predictions (via JSON)  
✅ Containerized with Docker  
✅ GitHub Actions for linting + testing

---

## 🚀 Quick Start

```bash
git clone https://github.com/Hedil-Acheche/hedil-rul-predictor.git
cd hedil-rul-predictor
docker-compose up --build
