# 📈 Demand Forecasting Studio

[Live App](https://bb-demand-forecasting.streamlit.app/)

[🇬🇧 English](#english) | [🇩🇪 Deutsch](#deutsch)

---

<a id="english"></a>
## 🇬🇧 English

An interactive retail demand simulation and inventory planning web application powered by **XGBoost** and **Streamlit**. Designed for pricing, merchandising, and supply chain teams to test pricing levers, promotional campaigns, and competitor positioning in real time.

### Business Value

* **Dynamic Demand Simulation:** Instantaneously predicts unit demand across product categories based on base price, discount depth, promotional status, competitor pricing, and current inventory.
* **Margin & Competitive Positioning:** Automatically calculates effective post-discount pricing and price gaps against competitors.
* **Proactive Stockout Alerts:** Compares current stock against forecasted demand to flag potential stockouts or excess inventory before campaigns launch.

### Key Features

* **Interactive Scenario Controls:** Sidebar sliders, toggles, and numeric inputs for adjusting pricing, discounts, promotions, and inventory levels.
* **Executive KPI Dashboard:** Real-time metric cards tracking Predicted Demand, Effective Price, Competitor Price Differential, and Post-Demand Stock Coverage.
* **Visual Supply vs. Demand Breakdown:** Clean Altair bar chart comparing available inventory directly against predicted unit demand.
* **Scenario Summary & Stockout Warnings:** Automated inventory health alerts paired with a structured parameter summary table.

### Tech Stack

* **Machine Learning:** Python, XGBoost, Scikit-Learn, Pandas, NumPy, Joblib
* **Web App & Visualization:** Streamlit, Altair

### 📂 Project Structure

```text
├── app.py                              # Main Streamlit dashboard application
├── models/
│   ├── xgboost_demand_model.pkl        # Trained XGBoost regression model
│   └── label_encoders.pkl              # Fitted categorical label encoders
├── requirements.txt                    # Python dependencies (Python 3.12+)
└── README.md
```
### Local Setup
Clone the repository:

```Bash
git clone [https://github.com/birgit2704/](https://github.com/birgit2704/)<your-repo-name>.git
cd <your-repo-name>
```
Create and activate a virtual environment (Python 3.12+):

```Bash
conda create -n demand-forecasting python=3.12 -y
conda activate demand-forecasting
```
Install dependencies:

```Bash
pip install -r requirements.txt
```

Run the application:

```Bash
streamlit run app.py
```
<a id="deutsch"></a>
## 🇩🇪 Deutsch
Eine interaktive Webanwendung zur Nachfragesimulation und Bestandsplanung im Einzelhandel auf Basis von XGBoost und Streamlit. Entwickelt für Pricing-, Merchandising- und Supply-Chain-Teams, um Preishebel, Werbekampagnen und die Wettbewerbspositionierung in Echtzeit zu testen.

### Geschäftlicher Mehrwert
- **Dynamische Nachfragesimulation:** Prognostiziert sofort die Stücknachfrage über verschiedene Produktkategorien hinweg auf Grundlage von Basispreis, Rabatthöhe, Aktionsstatus, Wettbewerbspreisen und aktuellem Lagerbestand.

- **Margen- & Wettbewerbspositionierung:** Berechnet automatisch den effektiven Verkaufspreis nach Rabattabzug sowie Preisabstände zum Wettbewerb.

- **Proaktive Fehlbestands-Warnungen:** Vergleicht den aktuellen Lagerbestand mit der prognostizierten Nachfrage, um drohende Engpässe oder Überbestände bereits vor Kampagnenstart zu erkennen.

### Hauptfunktionen
- **Interaktive Szenario-Steuerung:** Schieberegler, Schalter und Zahleneingabefelder in der Seitenleiste zur Anpassung von Preisen, Rabatten, Werbeaktionen und Lagerbeständen.

- **KPI-Dashboard:** Echtzeit-Kennzahlenkarten für prognostizierte Nachfrage, effektiven Preis, Preisdifferenz zum Wettbewerb und verbleibende Bestandsdeckung.

- **Visueller Vergleich von Angebot und Nachfrage:** Übersichtliches Altair-Balkendiagramm zum direkten Abgleich des verfügbaren Bestands mit der prognostizierten Nachfrage.

- **Szenario-Zusammenfassung & Bestandswarnungen:** Automatisierte Statusmeldungen zur Bestandssituation kombiniert mit einer strukturierten Übersichtstabelle der gewählten Parameter.

### Tech Stack
Machine Learning: Python, XGBoost, Scikit-Learn, Pandas, NumPy, Joblib

Web-App & Visualisierung: Streamlit, Altair

### 📂 Projektstruktur
```text
├── app.py                              # Hauptanwendung des Streamlit-Dashboards
├── models/
│   ├── xgboost_demand_model.pkl        # Trainiertes XGBoost-Regressionsmodell
│   └── label_encoders.pkl              # Angepasste Label-Encoder für kategoriale Merkmale
├── requirements.txt                    # Python-Abhängigkeiten (Python 3.12+)
└── README.md
```

### Lokale Einrichtung
Repository klonen:

```Bash
git clone [https://github.com/birgit2704/](https://github.com/birgit2704/)<your-repo-name>.git
cd <your-repo-name>
```
Virtuelle Umgebung erstellen und aktivieren (Python 3.12+):
``` Bash
conda create -n demand-forecasting python=3.12 -y
conda activate demand-forecasting
```
Abhängigkeiten installieren:

```Bash
pip install -r requirements.txt
```
Anwendung starten:

```Bash
streamlit run app.py
```
