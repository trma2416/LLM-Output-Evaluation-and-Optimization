import pandas as pd
from pathlib import Path

data_path = Path(__file__).resolve().parent.parent / "data" / "raw" / "raw_data.parquet"
def get_raw():
    if data_path.exists():
        print("data path already exits")
        df = pd.read_parquet(data_path)
    else:
        print("extracting data ...")
        df = pd.read_csv("hf://datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset/Bitext_Sample_Customer_Support_Training_Dataset_27K_responses-v11.csv")
        try:
            df.to_parquet(data_path)
            print(f"successfully wrote data to {data_path}")
        except Exception as e:
            print(f"failed to write to path with exception {e}")
  
    
if __name__ == "__main__":
    get_raw()