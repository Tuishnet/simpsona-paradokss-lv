from pathlib import Path
import pandas as pd

def nolasit_datus(cels):
    df = pd.read_excel(cels, sheet_name="IGA040", header=2, nrows=60)
    return df
def rename_columns(df):
    df = df.rename(columns={"Unnamed: 0": "raditajs", "Unnamed: 1": "dzimums", "Unnamed: 2": "grupa", "Unnamed: 3": "statuss", "Unnamed: 4": "limenis"})
    return df
def main() -> None:
    print("Laipni lūdzam ...")
    dati = nolasit_datus(Path("Tabula ar datiem.xlsx"))
    dati = rename_columns(dati)
    print(dati)
main()