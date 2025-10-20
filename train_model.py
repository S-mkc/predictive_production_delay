import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import roc_auc_score, accuracy_score
import pickle, os
from datetime import datetime, timedelta

#Simulate dataset
np.random.seed(42)
n = 150

start_dates = [datetime(2025,1,1) + timedelta(days=int(x)) for x in np.random.randint(0,365, size=n)]
raw_materials_pct = np.clip(np.random.normal(0.85, 0.2, size=n), 0, 1)
machine_availability = np.clip(np.random.normal(0.9, 0.15, size=n), 0, 1)
shift_capacity = np.clip(np.random.normal(0.9, 0.15, size=n), 0, 1)
workforce_availability = np.clip(np.random.normal(0.88, 0.18, size=n), 0, 1)
prior_delay_count = np.random.poisson(1.2, size=n)
vendor_lead_time = np.clip(np.random.normal(7, 4, size=n), 1, 30).astype(int)
complexity = np.random.choice(['Low','Medium','High'], size=n, p=[0.5,0.35,0.15])
assigned_ws = np.random.choice(['WS-A','WS-B','WS-C','WS-D'], size=n)
planned_duration = np.clip(np.random.normal(5,2,size=n),1,20).astype(int)

# Generate synthetic target
score = (1 - raw_materials_pct)*2 + (1 - machine_availability)*1.5 + (1 - workforce_availability)*1.2 \
        + (prior_delay_count*0.4) + (vendor_lead_time/30) \
        + np.where(complexity=='High', 0.8, np.where(complexity=='Medium',0.3,0))
prob = 1 / (1 + np.exp(- (score - 0.7)))
delayed = (np.random.rand(n) < prob).astype(int)

df = pd.DataFrame({
    'planned_start_date': start_dates,
    'raw_materials_pct': raw_materials_pct,
    'machine_availability_pct': machine_availability,
    'shift_capacity_pct': shift_capacity,
    'workforce_availability_pct': workforce_availability,
    'prior_delay_count': prior_delay_count,
    'vendor_lead_time_days': vendor_lead_time,
    'complexity': complexity,
    'assigned_workstation': assigned_ws,
    'planned_duration_days': planned_duration,
    'delay': delayed
})

#Feature encoding
df['complexity_enc'] = df['complexity'].map({'Low':0,'Medium':1,'High':2})
df = pd.get_dummies(df, columns=['assigned_workstation'], drop_first=True)

features = [
    'raw_materials_pct','machine_availability_pct','shift_capacity_pct','workforce_availability_pct',
    'prior_delay_count','vendor_lead_time_days','complexity_enc','planned_duration_days'
] + [c for c in df.columns if c.startswith('assigned_workstation_')]

X = df[features]
y = df['delay']

#Train models
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

lr = LogisticRegression(max_iter=1000)
lr.fit(X_train, y_train)
probs = lr.predict_proba(X_test)[:,1]
auc = roc_auc_score(y_test, probs)
acc = accuracy_score(y_test, lr.predict(X_test))

print(f"Logistic Regression trained. AUC={auc:.3f}, ACC={acc:.3f}")

#Save model
model_dict = {'model': lr, 'features': features, 'model_type': 'logistic_regression'}

save_path = os.path.expanduser('~/frappe-bench/apps/predictive_production_delay/predictive_production_delay/ai_models')
os.makedirs(save_path, exist_ok=True)

model_file = os.path.join(save_path, 'delay_model.pkl')
with open(model_file, 'wb') as f:
    pickle.dump(model_dict, f)

print(f"Model saved at: {model_file}")
