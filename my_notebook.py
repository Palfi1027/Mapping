import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium")


@app.cell
def _():
    import pandas as pd
    import geopandas as gpd
    import h3
    import plotly.express as px
    import matplotlib.pyplot as plt
    import leafmap.kepler as leafmap
    from sklearn.cluster import DBSCAN
    from shapely.geometry import Polygon, box
    from pathlib import Path
    from urllib.parse import urlencode
    from urllib.request import urlopen
    from datetime import datetime, timezone

    return gpd, pd, px


@app.cell
def _(pd):
    df_raw = pd.read_csv("data/deadlyaccidents.csv", sep=";", encoding="utf-8", header=None)
    return (df_raw,)


@app.cell
def _(df_raw):
    import re

    years = df_raw.iloc[1, 1:11].astype(int).tolist()     # 2016 ... 2025
    body = df_raw.iloc[2:11, :11].copy()
    body.columns = ["Bundesland"] + years

    for y in years:
        body[y] = body[y].astype(str).map(lambda v: float(re.sub(r"[^\d]", "", v)))

    df_long = body.melt(id_vars="Bundesland", var_name="Year", value_name="Value")
    df_long["Year"] = df_long["Year"].astype(str)

    print(body.head())
    print(sorted(df_long["Bundesland"].unique()))
    return (df_long,)


@app.cell
def _(df_long, gdf):
    print(set(df_long["Bundesland"]) - set(gdf["name"]))
    return


@app.cell
def _(df_long, gpd):
    url = "https://raw.githubusercontent.com/ginseng666/GeoJSON-TopoJSON-Austria/master/2021/simplified-99.9/laender_999_geo.json"
    gdf = gpd.read_file(url)
    print(gdf.columns.tolist())
    print(set(df_long["Bundesland"]) - set(gdf["name"]))   # should be empty
    print(set(gdf["name"]) - set(df_long["Bundesland"]))   # should be empty
    return (gdf,)


@app.cell
def _(df_long, gdf, px):
    fig = px.choropleth(
        df_long,
        geojson=gdf.__geo_interface__,
        locations="Bundesland",
        featureidkey="properties.name",
        color="Value",
        animation_frame="Year",
        color_continuous_scale="OrRd",
        range_color=(df_long["Value"].min(), df_long["Value"].max()),
        title="Value by Bundesland, 2016-2025",
    )
    fig.update_geos(fitbounds="locations", visible=False)
    fig.update_layout(margin=dict(l=0, r=0, t=40, b=0))
    fig.show()
    return


if __name__ == "__main__":
    app.run()
