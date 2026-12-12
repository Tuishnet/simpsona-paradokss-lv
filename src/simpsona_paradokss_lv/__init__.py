from pathlib import Path
import pandas as pd

def nolasit_datus(cels):
    pd.read_excel("Tabula ar datiem.xlsx", sheet_name="IGA040", header=2, nrows=59)

def main() -> None:
    print("Laipni lūdzam ...")