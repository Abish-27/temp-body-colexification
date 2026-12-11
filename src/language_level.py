def one_row_per_language(df, tie_value=1):


    d = df.dropna(subset=["Glottocode", "Family_Cluster"])
    agg = {
        "share": ("Colexified", "mean"),
        "varieties": ("Colexified", "size"),
        "Family": ("Family_Cluster", "first"),
        "Latitude": ("Latitude", "mean"),
        "Longitude": ("Longitude", "mean"),
    }
    if "Temperature_C" in d.columns:
        agg["temp"] = ("Temperature_C", "first")
    out = d.groupby(["Pair", "Glottocode"], as_index=False).agg(**agg)
    out = out.rename(columns={"Pair": "pair"})

    if tie_value == 1:
        out["colexified"] = (out.share >= 0.5).astype(int)
    else:
        out["colexified"] = (out.share > 0.5).astype(int)
    out["tie"] = out.share == 0.5
    return out
