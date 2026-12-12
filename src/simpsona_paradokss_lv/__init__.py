from pathlib import Path
import pandas as pd

def nolasit_datus(cels):
    df = pd.read_excel(cels, sheet_name="IGA040", header=2, nrows=60)
    return df
def rename_columns(df):
    df = df.rename(columns={"Unnamed: 0": "raditajs", 
                            "Unnamed: 1": "dzimums", 
                            "Unnamed: 2": "grupa", 
                            "Unnamed: 3": "statuss", 
                            "Unnamed: 4": "limenis"})
    return df
def fill_nan(df):
    df[[ "raditajs", "dzimums"]] = df[[ "raditajs", "dzimums"]].ffill()
    return df
def atstat_tikai_absolventus(df):
    df = df[df["raditajs"] == "Absolventi"]
    df = df.reset_index(drop=True)
    df[GADI] = df[GADI].astype(int)
    return df
GADI = [str(g) for g in range(2015, 2026)]
def delete_raditajs_statuss_limenis(df):
    df = df.drop(columns=["raditajs", "statuss", "limenis"])
    return df
def citurneklasificetas_check(df):
    citur = df[df["grupa"] == "Citur neklasificētās tematiskās grupas"]
    assert citur["2015"].sum() == 0, "2015. gadā grupā Citur ir absolventi"
    assert citur["2025"].sum() == 0, "2025. gadā grupā Citur ir absolventi"
def delete_citur_neklasificetas(df):
    df = df[df["grupa"] != "Citur neklasificētās tematiskās grupas"]
    df = df.reset_index(drop=True)
    return df
def sum_checks(df):
    grupas = df[df["grupa"] != "Pavisam"].groupby("dzimums")[GADI].sum()
    kopa = df[df["grupa"] == "Pavisam"].set_index("dzimums")[GADI]
    assert grupas.sort_index().equals(kopa.sort_index()), "Grupu summa nesakrīt ar Pavisam"
    man = df[df["dzimums"] == "Vīrieši"].set_index("grupa")[GADI]
    woman = df[df["dzimums"] == "Sievietes"].set_index("grupa")[GADI]
    man_and_woman = man+woman
    kopa = df[df["dzimums"] == "Pavisam"].set_index("grupa")[GADI]
    assert man_and_woman.sort_index().equals(kopa.sort_index())

def main() -> None:
    print("Laipni lūdzam ...")
    dati = nolasit_datus(Path("Tabula ar datiem.xlsx"))
    dati = rename_columns(dati)
    dati = fill_nan(dati)
    dati = atstat_tikai_absolventus(dati)
    dati = delete_raditajs_statuss_limenis(dati)
    citurneklasificetas_check(dati)
    dati = delete_citur_neklasificetas(dati)
    sum_checks(dati)
    print(dati)
if __name__ == "__main__":
    main()