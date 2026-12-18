from pathlib import Path
lazy import pandas as pd
lazy import matplotlib.pyplot as plt

ε = 0.003
GADI = [str(g) for g in range(2015, 2026)]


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
    assert man_and_woman.sort_index().equals(kopa.sort_index()), "Vīrieši + sievietes ≠ Pavisam"


def gatavi_dati(cels):
    df = nolasit_datus(cels)
    df = rename_columns(df)
    df = fill_nan(df)
    df = atstat_tikai_absolventus(df)
    df = delete_raditajs_statuss_limenis(df)
    citurneklasificetas_check(df)
    df = delete_citur_neklasificetas(df)
    sum_checks(df)
    dati = df
    return dati


def aprekinat_ipatsvarus(df):
    N_tab = df[df["dzimums"] == "Pavisam"].set_index("grupa")[GADI]
    S_tab = df[df["dzimums"] == "Sievietes"].set_index("grupa")[GADI]
    N = N_tab.loc["Pavisam"]
    N_g = N_tab.drop("Pavisam")
    S = S_tab.loc["Pavisam"]
    S_g = S_tab.drop("Pavisam")
    p_g = S_g / N_g
    w_g = N_g / N
    P = S / N
    assert ((w_g.sum() - 1).abs() < 1e-9).all(), "Svaru summa ≠ 1"
    assert (((w_g * p_g).sum() - P).abs() < 1e-9).all(), "Formula (4) neizpildās"
    return p_g, w_g, P


def dekompozicija(p_g, w_g, P, g0="2015", g1="2025"):
    Δp_g = p_g[g1] - p_g[g0]
    ΔP = P[g1] - P[g0]
    Δw_g = w_g[g1] - w_g[g0]
    w̄_g = (w_g[g1] + w_g[g0])/2
    p̄_g = (p_g[g1] + p_g[g0])/2
    E_I = (w̄_g*Δp_g).sum()
    E_S = (p̄_g*Δw_g).sum()
    assert abs((E_I+E_S)-ΔP) < 1e-9, "E_I + E_S ≠ ΔP"
    return Δp_g, ΔP, E_I, E_S


def stingrais_paradokss(Δp_g, ΔP):
    return ((Δp_g > 0).all() and ΔP < 0) or ((Δp_g < 0).all() and ΔP > 0)


def vajinatais_paradokss(Δp_g, ΔP):
    return ((Δp_g.abs() < ε).all() and abs(ΔP) >= ε) or (((Δp_g > 0).all() or (Δp_g < 0).all()) and abs(ΔP) < ε)


def tabula_grupas(p_g, w_g, g0="2015", g1="2025"):
    Δp_g = p_g[g1] - p_g[g0]
    Δw_g = w_g[g1] - w_g[g0]
    w̄_g = (w_g[g1] + w_g[g0])/2
    p̄_g = (p_g[g1] + p_g[g0])/2
    tab_grupas = pd.DataFrame({
    "p_2015": p_g[g0],
    "p_2025": p_g[g1],
    "Δp_g": Δp_g,
    "w_2015": w_g[g0],
    "w_2025": w_g[g1],
    "Δw_g": Δw_g,
    "E_I_g": w̄_g * Δp_g,
    "E_S_g": p̄_g * Δw_g,
    })
    return (tab_grupas*100).round(2)


def tabula_kopa(P, E_I, E_S, g0="2015", g1="2025"):
    tab_kopa = pd.DataFrame({
        "P_2015": P[g0],
        "P_2025": P[g1],
        "ΔP": P[g1]-P[g0],
        "E_I": E_I,
        "E_S": E_S,
    }, index=["Pavisam"])
    return (tab_kopa * 100).round(2)


def saglabat_tabulas(tab_grupas, tab_kopa, mape):
    tab_grupas.to_excel(mape / "tabula_grupas.xlsx")
    tab_kopa.to_excel(mape / "tabula_kopa.xlsx")


def grafiks_P(P, mape):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.set_ylim(60, 70)
    ax.plot(GADI, P * 100, marker="o")
    ax.set_xlabel("Gads")
    ax.set_ylabel("Sieviešu īpatsvars, %")
    fig.savefig(mape / "grafiks_P.png", dpi=200, bbox_inches="tight")
    plt.close(fig)


def grafiks_p_g(p_g, mape):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for grupa in p_g.index:
        ax.plot(GADI, p_g.loc[grupa]*100, marker="o", label=grupa)
    ax.legend(bbox_to_anchor=(1.02, 1), loc="upper left", fontsize=8)
    ax.set_ylabel("Sieviešu īpatsvars, %")
    ax.set_xlabel("Gads")
    fig.savefig(mape / "grafiks_p_g.png", dpi=200, bbox_inches="tight")
    plt.close(fig)


def grafiks_w_g(w_g, mape):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for grupa in w_g.index:
        ax.plot(GADI, w_g.loc[grupa]*100, marker="o", label=grupa)
    ax.legend(bbox_to_anchor=(1.02, 1), loc="upper left", fontsize=8)
    ax.set_ylabel("Grupas īpatsvars absolventu skaitā, %")
    ax.set_xlabel("Gads")
    fig.savefig(mape / "grafiks_w_g.png", dpi=200, bbox_inches="tight")
    plt.close(fig)


def grafiks_dekompozicija(tab_grupas, mape):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    tab_grupas[["E_I_g", "E_S_g"]].rename(columns={
        "E_I_g": "Iekšgrupu efekts",
        "E_S_g": "Struktūras efekts",
    }).plot.barh(ax=ax)
    ax.set_xlabel("Ieguldījums ΔP, pp")
    ax.invert_yaxis()
    ax.set_ylabel("")
    ax.axvline(0, color="black", linewidth=0.8)
    fig.savefig(mape / "grafiks_E_I_E_S.png", dpi=200, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    mape = Path("Rezultati")
    mape.mkdir(exist_ok=True)
    dati = gatavi_dati("Tabula ar datiem.xlsx")
    p_g, w_g, P = aprekinat_ipatsvarus(dati)
    Δp_g, ΔP, E_I, E_S = dekompozicija(p_g, w_g, P)
    print("Stingrais paradokss:", stingrais_paradokss(Δp_g, ΔP))
    print("Vājinātais paradokss:", vajinatais_paradokss(Δp_g, ΔP))
    tab1 = tabula_grupas(p_g, w_g)
    tab2 = tabula_kopa(P, E_I, E_S)
    saglabat_tabulas(tab1, tab2, mape)
    grafiks_P(P, mape)
    grafiks_p_g(p_g, mape)
    grafiks_w_g(w_g, mape)
    grafiks_dekompozicija(tab1, mape)
    print("Gatavs Mape:", mape)


if __name__ == "__main__":
    main()
