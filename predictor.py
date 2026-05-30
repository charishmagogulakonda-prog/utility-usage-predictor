import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

def train_and_predict_usage(data_file):
    """Train ML model and make prediction"""
    try:
        # Load data
        df = pd.read_csv(data_file)
        
        if len(df) < 3:
            print("\n✗ Need at least 3 records to train model.")
            print("  Please add more data first (option 1)")
            return
        
        # Let user choose utility type
        print("\n--- Train Model & Predict ---")
        print("Available utilities:", df["utility_type"].unique())
        utility_type = input("Which utility to predict? ").lower()
        
        # Filter data for selected utility
        df_filtered = df[df["utility_type"] == utility_type].copy()
        
        if len(df_filtered) < 2:
            print(f"✗ Need at least 2 records for {utility_type}")
            return
        
        # Prepare data for ML
        df_filtered["date"] = pd.to_datetime(df_filtered["date"])
        df_filtered["days"] = (df_filtered["date"] - df_filtered["date"].min()).dt.days
        
        # Features (X) and target (y)
        X = df_filtered[["days"]].values
        y = df_filtered["value"].values
        
        # Train model
        model = LinearRegression()
        model.fit(X, y)
        
        # Show model performance
        print(f"\n📈 Model trained successfully!")
        print(f"   R² Score (accuracy): {model.score(X, y):.3f}")
        
        # Make prediction
        days_ahead = int(input(f"\nHow many days ahead to predict? (1-30): "))
        
        if days_ahead < 1 or days_ahead > 30:
            print("⚠️  Using 7 days as default")
            days_ahead = 7
        
        future_days = np.array([[df_filtered["days"].max() + days_ahead]])
        prediction = model.predict(future_days)
        
        # Show results
        print("\n" + "="*50)
        print(f"🔮 PREDICTION for {utility_type.upper()}")
        print("="*50)
        print(f"Last recorded date: {df_filtered['date'].max().strftime('%Y-%m-%d')}")
        print(f"Prediction for: {days_ahead} days later")
        print(f"📊 Expected usage: {prediction[0]:.2f}")
        
        # Show trend
        if model.coef_[0] > 0:
            print(f"📈 Trend: Increasing (+{model.coef_[0]:.2f} per day)")
        else:
            print(f"📉 Trend: Decreasing ({model.coef_[0]:.2f} per day)")
        print("="*50)
        
    except ValueError as e:
        print(f"\n✗ Invalid input: {e}")
    except Exception as e:
        print(f"\n✗ Error: {e}")