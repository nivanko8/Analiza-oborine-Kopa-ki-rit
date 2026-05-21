import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import pearson3

trajanja=["1h","2h","3h","6h","12h","24h"]
trajanja_broj=[1,2,3,6,12,24]

T=[2,5,10,20,25,50,100]


def izracunaj_itp(df):

    rezultati=[]

    for trajanje in trajanja:

        podaci=df[trajanje].dropna()

        log_podaci=np.log10(podaci)

        srednja=log_podaci.mean()
        std=log_podaci.std(ddof=1)
        skew=log_podaci.skew()

        for t in T:

            p=1-1/t

            yT=pearson3.ppf(
                p,
                skew,
                loc=srednja,
                scale=std
            )

            PT=10**yT

            rezultati.append({
                "trajanje":trajanje,
                "T":t,
                "oborina_mm":round(PT,2)
            })

    df_rez=pd.DataFrame(rezultati)

    df_DTP=df_rez.pivot(
        index="trajanje",
        columns="T",
        values="oborina_mm"
    )

    df_DTP=df_DTP.loc[trajanja]

    df_ITP=df_DTP.copy()

    for trajanje in trajanja:

        sati=int(trajanje.replace("h",""))

        df_ITP.loc[trajanje]=(
            df_ITP.loc[trajanje]/sati
        )

    df_ITP=df_ITP.round(2)

    return df_DTP,df_ITP


def nacrtaj_itp(df_ITP):

    fig,ax=plt.subplots(figsize=(10,6))

    for t in T:

        ax.plot(
            trajanja_broj,
            df_ITP.loc[trajanja,t],
            marker="o",
            label=f"T={t} god"
        )

    ax.set_xscale("log")
    ax.set_yscale("log")

    ax.set_xticks(trajanja_broj)
    ax.set_xticklabels([
        "1",
        "2",
        "3",
        "6",
        "12",
        "24"
    ])

    ax.set_xlabel("Trajanje oborine,t(h)")
    ax.set_ylabel("Intenzitet oborine,i(mm/h)")
    ax.set_title("ITP krivulje(Log-Pearson III)")

    ax.legend()

    ax.grid(
        True,
        which="both",
        linestyle="--",
        alpha=0.5
    )

    plt.tight_layout()

    return fig
