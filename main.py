import pandas as pd
import os
from predictor import train_and_predict_usage

# File to store data
DATA_FILE = "usage_data.csv"

def ensure_file_exists():
    """Create CSV file if it doesn't exist"""
    if not os.path.exists(DATA_FILE):
        df = pd.DataFrame(columns=["date", "utility_type", "value"])
        df.to_csv(DATA_FILE, index=False)
        print("✓ Created new data file")

def add_usage():
    """Add new utility usage record"""
    try:
        print("\n--- Add New Usage Record ---")
        date = input("Date (YYYY-MM-DD): ")
        utility = input("Utility type (electricity/water/gas): ").lower()
        value = float(input("Usage value: "))
        
        # Read existing data
        df = pd.read_csv(DATA_FILE)
        
        # Add new row
        new_row = pd.DataFrame({
            "date": [date],
            "utility_type": [utility],
            "value": [value]
        })
        df = pd.concat([df, new_row], ignore_index=True)
        
        # Save back
        df.to_csv(DATA_FILE, index=False)
        print(f"✓ Added: {date} - {utility}: {value}")
        
    except ValueError:
        print("✗ Error: Please enter a valid number")
    except Exception as e:
        print(f"✗ Error: {e}")

def view_data():
    """Display all usage records"""
    try:
        df = pd.read_csv(DATA_FILE)
        
        if len(df) == 0:
            print("\n📭 No data available. Add some records first!")
            return
        
        print("\n" + "="*60)
        print("CURRENT USAGE DATA")
        print("="*60)
        print(df.to_string(index=False))
        print("="*60)
        print(f"Total records: {len(df)}")
        
        # Show summary by utility type
        print("\n📊 Summary:")
        summary = df.groupby("utility_type")["value"].agg(["count", "mean", "min", "max"])
        print(summary)
        
    except Exception as e:
        print(f"✗ Error reading file: {e}")

def delete_data():
    """Delete a specific record"""
    try:
        df = pd.read_csv(DATA_FILE)
        
        if len(df) == 0:
            print("\n📭 No data to delete")
            return
        
        view_data()
        row_num = int(input("\nEnter row number to delete (0-based): "))
        
        if 0 <= row_num < len(df):
            deleted = df.iloc[row_num]
            df = df.drop(row_num).reset_index(drop=True)
            df.to_csv(DATA_FILE, index=False)
            print(f"✓ Deleted: {deleted['date']} - {deleted['utility_type']}: {deleted['value']}")
        else:
            print("✗ Invalid row number")
            
    except ValueError:
        print("✗ Please enter a valid number")
    except Exception as e:
        print(f"✗ Error: {e}")

def show_menu():
    """Display main menu"""
    print("\n" + "="*40)
    print("   UTILITY USAGE PREDICTOR")
    print("="*40)
    print("1. 📝 Add usage data")
    print("2. 👁️  View all data")
    print("3. 🗑️  Delete record")
    print("4. 🤖 Train & predict")
    print("5. 🚪 Exit")
    print("-"*40)

def main():
    """Main program loop"""
    ensure_file_exists()
    
    while True:
        show_menu()
        choice = input("Choose option (1-5): ")
        
        if choice == "1":
            add_usage()
        elif choice == "2":
            view_data()
        elif choice == "3":
            delete_data()
        elif choice == "4":
            train_and_predict_usage(DATA_FILE)
        elif choice == "5":
            print("\n👋 Goodbye! Thanks for using Utility Predictor")
            break
        else:
            print("✗ Invalid choice. Please enter 1-5")

if __name__ == "__main__":
    main()