# EcoTrack AI 🌱

EcoTrack AI is an educational carbon-footprint analyzer. It estimates monthly emissions from household electricity, private travel, public transport, flights, diet and waste; visualizes category contributions; and suggests practical reduction actions.

> **Important:** This is an educational estimator, not an official carbon audit. The included emission factors are illustrative and are not location-specific. The ML training data is synthetic and does not validate real-world accuracy.

## Features
- Monthly carbon-footprint calculator
- Category-wise emissions chart
- Personalized sustainability suggestions
- Random Forest regression demonstration
- Downloadable monthly CSV report
- Transparent calculation factors and limitations

## Tech stack
Python · Streamlit · Pandas · scikit-learn · Random Forest Regression

## Folder structure
```text
EcoTrack-AI/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .streamlit/
│   └── config.toml
├── data/
│   └── synthetic_training_data.csv
├── src/
│   └── ecotrack/
│       ├── __init__.py
│       ├── calculator.py
│       └── model.py
└── tests/
    └── test_calculator.py
```

## Run on Windows PowerShell
1. Extract the ZIP.
2. Open the `EcoTrack-AI` folder in VS Code.
3. Open Terminal → New Terminal.
4. Run these commands:

```powershell
py -m venv venv
.\venv\Scripts\python.exe -m pip install --upgrade pip
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m streamlit run app.py
```

Open `http://localhost:8501` in your browser. Stop the server with `Ctrl + C`.

If port 8501 is busy:
```powershell
.\venv\Scripts\python.exe -m streamlit run app.py --server.port 8502
```

## How to use
1. Enter your monthly activity values in the sidebar.
2. Select the typical diet and household size.
3. Click **Calculate my footprint**.
4. Review total emissions, category chart and suggested actions.
5. Download the CSV report.

## Run tests
```powershell
.\venv\Scripts\python.exe -m pip install pytest
.\venv\Scripts\python.exe -m pytest -q
```

## Methodology
The sample calculator uses illustrative factors defined in `src/ecotrack/calculator.py`. Replace these with reliable, current, region-specific factors (and cite them) for any serious study. The Random Forest is trained on synthetic data generated only to demonstrate the workflow; the transparent calculator is the primary estimate shown alongside it.

## Push to GitHub
Create a new empty repository named `EcoTrack-AI` on GitHub. Do not initialize it with a README or `.gitignore`.

From PowerShell, inside the extracted project folder:

```powershell
git init
git add .
git commit -m "Initial commit: EcoTrack AI carbon footprint analyzer"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/EcoTrack-AI.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username.

If `origin` already exists:
```powershell
git remote -v
git remote set-url origin https://github.com/YOUR-USERNAME/EcoTrack-AI.git
git push -u origin main
```

## Responsible use
- Results are approximate and depend on the selected factors and user inputs.
- Do not present synthetic-data model output as validated measurement.
- Avoid collecting unnecessary personal data.
- For public or research use, document sources, geography, year and uncertainty for every emission factor.

## Future improvements
- Region-specific grid electricity factors
- Historical trend dashboard and account profiles
- Household comparison with opt-in anonymized data
- More detailed food and product lifecycle estimates
- Model validation using real, consented and documented datasets
