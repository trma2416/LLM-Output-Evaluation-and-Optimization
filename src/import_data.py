import pandas as pd
from pathlib import Path

data_path = Path(__file__).resolve().parent.parent / "data" / "raw" / "raw_data.parquet"

df = pd.read_csv("hf://datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset/Bitext_Sample_Customer_Support_Training_Dataset_27K_responses-v11.csv")
df.to_parquet(data_path)