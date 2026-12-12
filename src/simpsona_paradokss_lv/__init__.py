from pathlib import Path
import pandas as pd

def nolasit_datus(cels):
    df = pd.read_excel(cels, sheet_name="IGA040", header=2, nrows=60)
    return df
def main() -> None:
    print("Laipni lūdzam ...")
    dati = nolasit_datus(Path("Tabula ar datiem.xlsx"))
    print(dati)