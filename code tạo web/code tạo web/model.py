import pandas as pd

def load_data():
    df = pd.read_csv("Bank_Data_VCB_TCB_BID.csv")
    return df

def get_bank_data(stock):
    df = load_data()
    return df[df["Bank"] == stock]