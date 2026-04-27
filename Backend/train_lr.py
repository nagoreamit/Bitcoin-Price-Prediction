import pandas as pd
import numpy as np
import requests
import joblib

from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error

# ---------------- DATA ----------------
def get_data():
    url = "https://api.binance.com/api/v3/klines?symbol=BTCUSDT&interval=1d&limit=1000"
    data = requests.get(url).json()

    df = pd.DataFrame(data, columns=[
        "time","open","high","low","close","volume",
        "close_time","qav","trades","tbbav","tbqav","ignore"
    ])

    for col in ["open","high","low","close","volume"]:
        df[col] = pd.to_numeric(df[col])

    return df

# ---------------- FEATURES ----------------
def create_features(df):
    df['returns'] = df['close'].pct_change()
    df['vol_change'] = df['volume'].pct_change()

    df['sma_10'] = df['close'].rolling(10).mean()
    df['ema_10'] = df['close'].ewm(span=10).mean()
    df['volatility'] = df['close'].rolling(10).std()

    df['momentum'] = df['close'] - df['close'].shift(5)

    df['lag1'] = df['returns'].shift(1)
    df['lag2'] = df['returns'].shift(2)

    df['target'] = df['close'].pct_change().shift(-1)

    df.dropna(inplace=True)

    return df

# ---------------- FEATURES LIST ----------------
features = [
    'returns','vol_change',
    'sma_10','ema_10',
    'volatility','momentum',
    'lag1','lag2'
]

# ---------------- SPLIT ----------------
def split_data(df):
    X = df[features]
    y = df['target']

    split = int(len(df) * 0.8)

    return X[:split], X[split:], y[:split], y[split:]

# ---------------- TRAIN ----------------
def train_model(X_train, X_test, y_train, y_test):
    scaler = StandardScaler()

    # KEEP DataFrame structure
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    model = Ridge(alpha=1.0)
    model.fit(X_train_scaled, y_train)

    preds = model.predict(X_test_scaled)

    rmse = np.sqrt(mean_squared_error(y_test, preds))
    print("✅ RMSE:", rmse)

    # 🔥 IMPORTANT: store feature names
    scaler.feature_names_in_ = X_train.columns

    return model, scaler

# ---------------- SAVE ----------------
def save(model, scaler):
    joblib.dump(model, "lr_model.pkl")
    joblib.dump(scaler, "lr_scaler.pkl")
    print("✅ Model saved successfully")

# ---------------- RUN ----------------
df = get_data()
df = create_features(df)

X_train, X_test, y_train, y_test = split_data(df)

model, scaler = train_model(X_train, X_test, y_train, y_test)

save(model, scaler)