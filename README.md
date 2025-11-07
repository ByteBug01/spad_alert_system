# AI-Based Train Signal Violation Predictor (SPAD Alert System)

An *AI-powered railway safety system* that predicts the risk of a train passing a red signal (SPAD – Signal Passed At Danger) using real-time operational parameters such as speed, braking distance, driver alertness, and weather conditions.

Built as a demonstration for how *AI + IoT + Railway Systems* can together prevent accidents like the 2025 Chhattisgarh train collision.

---

## 🎯 Project Objective
To design a predictive system that *alerts before a train crosses a danger signal*, helping reduce human error and prevent collisions.

The model predicts *risk level* (High Risk / Safe) based on real-time operational inputs.

---

##  Key Features
- *AI/ML Model (Logistic Regression):* Predicts probability of SPAD (Signal Passed At Danger).  
- *Streamlit Dashboard:* Real-time interactive web interface for input and alert visualization.  
- *Context-Aware Inputs:* Considers speed, distance, braking, alertness, and weather.  
- *Dynamic Alerts:*  
  - Red box for High Risk (Possible SPAD)  
  - Green box for Safe operation  
- *Visual Insights:* Extendable with safety plots, ROC curves, or time-based predictions.

---

## ⚙ Tech Stack

| Category | Tools / Libraries |
|-----------|-------------------|
| Programming | Python 3.x |
| Machine Learning | scikit-learn, pandas, numpy |
| Visualization | matplotlib, Streamlit |
| Model Persistence | joblib |
| Deployment | Streamlit Community Cloud |

---
## Why I made this Project?
In India, many train collisions stem from SPAD (Signal Passed At Danger) incidents where trains fail to stop at red signals.
This project shows how AI-driven prediction systems can enhance safety and integrate with:

KAVACH – Indian Railways Automatic Train Protection System

Driver vigilance monitoring systems

IoT-based control room analytics


### Future Vision:

Integration with real-time GPS and signal systems

Onboard driver alert AI assistant

Automated braking trigger upon SPAD prediction

