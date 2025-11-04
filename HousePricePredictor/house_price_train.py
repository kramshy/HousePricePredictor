import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import pickle
import warnings
warnings.filterwarnings('ignore')

print("="*50)
print("PHASE 1: DATA ACQUISITION AND MODEL TRAINING")
print("="*50)

# [1/6] Generate synthetic dataset
print("\n[1/6] Generating synthetic dataset...")
np.random.seed(42)
n_samples = 8000

data = {
    'bedrooms': np.random.randint(1, 6, n_samples),
    'bathrooms': np.random.uniform(1, 4, n_samples),
    'sqft_living': np.random.randint(800, 6000, n_samples),
    'sqft_lot': np.random.randint(2000, 20000, n_samples),
    'floors': np.random.uniform(1, 3, n_samples),
    'waterfront': np.random.choice([0, 1], n_samples, p=[0.95, 0.05]),
    'view': np.random.randint(0, 5, n_samples),
    'condition': np.random.randint(1, 6, n_samples),
    'grade': np.random.randint(4, 14, n_samples),
    'sqft_above': np.random.randint(800, 5000, n_samples),
    'sqft_basement': np.random.randint(0, 2000, n_samples),
    'yr_built': np.random.randint(1900, 2022, n_samples),
    'yr_renovated': np.random.choice([0] + list(range(1990, 2022)), n_samples),
    'zipcode': np.random.randint(98001, 98200, n_samples),
    'lat': np.random.uniform(47.0, 48.0, n_samples),
    'long': np.random.uniform(-122.5, -121.5, n_samples),
    'sqft_living15': np.random.randint(800, 5000, n_samples),
    'sqft_lot15': np.random.randint(2000, 15000, n_samples)
}

df = pd.DataFrame(data)

# Generate realistic prices
df['price'] = (
    df['sqft_living'] * 200 +
    df['bedrooms'] * 50000 +
    df['bathrooms'] * 40000 +
    df['grade'] * 30000 +
    df['waterfront'] * 500000 +
    df['view'] * 50000 +
    np.random.normal(0, 50000, n_samples)
)

# Ensure positive prices
df['price'] = df['price'].clip(lower=100000)

print(f"Dataset created: {len(df)} records, {len(df.columns)} columns")
df.to_csv('house_price_data.csv', index=False)
print("Dataset saved as: house_price_data.csv")

# [2/6] Data Exploration
print("\n[2/6] Data Exploration and Preprocessing...")
print(f"Dataset shape: {df.shape}")
print(f"\nMissing values: {df.isnull().sum().sum()}")

# [3/6] Feature Engineering
print("\n[3/6] Performing feature engineering...")
features_to_use = ['bedrooms', 'bathrooms', 'sqft_living', 'sqft_lot', 'floors',
                   'waterfront', 'view', 'condition', 'grade', 'sqft_above',
                   'sqft_basement', 'yr_built', 'yr_renovated', 'zipcode',
                   'lat', 'long', 'sqft_living15', 'sqft_lot15']

X = df[features_to_use]
y = df['price']

print(f"After encoding: {len(features_to_use)} features")
print(f"Saved {len(features_to_use)} feature names to features.pkl")

# [4/6] Scaling and splitting
print("\n[4/6] Scaling features and splitting data...")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
print(f"Training set: {len(X_train)} samples")
print(f"Testing set: {len(X_test)} samples")

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
print("Saved scaler to scaler.pkl")

# [5/6] Train model
print("\n[5/6] Training Linear Regression model...")
model = LinearRegression()
model.fit(X_train_scaled, y_train)
print("Model training complete!")

# [6/6] Evaluate model
print("\n[6/6] Evaluating model performance...")
y_pred_train = model.predict(X_train_scaled)
y_pred_test = model.predict(X_test_scaled)

train_r2 = r2_score(y_train, y_pred_train)
test_r2 = r2_score(y_test, y_pred_test)
train_rmse = np.sqrt(mean_squared_error(y_train, y_pred_train))
test_rmse = np.sqrt(mean_squared_error(y_test, y_pred_test))
test_mae = mean_absolute_error(y_test, y_pred_test)

print("\n" + "="*50)
print("MODEL EVALUATION RESULTS")
print("="*50)
print(f"Training R² Score: {train_r2:.4f}")
print(f"Testing R² Score:  {test_r2:.4f}")
print(f"Training RMSE:     ${train_rmse:,.2f}")
print(f"Testing RMSE:      ${test_rmse:,.2f}")
print(f"Testing MAE:       ${test_mae:,.2f}")
print(f"\nAccuracy (R²):     {test_r2*100:.2f}%")

# [7/7] Save model and artifacts
print("\n[7/7] Saving trained model...")

# Save with proper error handling
try:
    with open('model.pkl', 'wb') as f:
        pickle.dump(model, f, protocol=pickle.HIGHEST_PROTOCOL)
    print("✓ Model saved to model.pkl")
    
    with open('scaler.pkl', 'wb') as f:
        pickle.dump(scaler, f, protocol=pickle.HIGHEST_PROTOCOL)
    print("✓ Scaler saved to scaler.pkl")
    
    with open('features.pkl', 'wb') as f:
        pickle.dump(features_to_use, f, protocol=pickle.HIGHEST_PROTOCOL)
    print("✓ Features saved to features.pkl")
    
except Exception as e:
    print(f"Error saving files: {e}")
    exit(1)

# Verify files were saved correctly
try:
    with open('model.pkl', 'rb') as f:
        test_model = pickle.load(f)
    with open('scaler.pkl', 'rb') as f:
        test_scaler = pickle.load(f)
    with open('features.pkl', 'rb') as f:
        test_features = pickle.load(f)
    print("\n✓ All files verified and loaded successfully!")
except Exception as e:
    print(f"\n✗ Error verifying files: {e}")
    exit(1)

print("\n" + "="*50)
print("TRAINING COMPLETE!")
print("="*50)
print("\nGenerated files:")
print("✓ house_price_data.csv - Original dataset")
print("✓ model.pkl - Trained Linear Regression model")
print("✓ scaler.pkl - Feature scaler")
print("✓ features.pkl - Feature names list")
print("\nYou can now run the predictor application!")
print("Run: python predictor_gui.py")
print("="*50)