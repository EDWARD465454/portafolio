"""Descarga precios diarios de 2024 desde Yahoo Finance (API pública de gráficos) y los guarda en datos/precios_2024.csv.
Activos: acciones, ETF y futuros de commodities; ^IRX (letra del Tesoro a 13 semanas) como tasa libre de riesgo.
Uso: python3 proyectos/bloomberg-trading-challenge/codigo/bajar_datos.py"""
import os, json, time, urllib.request, datetime as dt
import pandas as pd
AQUI = os.path.dirname(os.path.abspath(__file__))
ACTIVOS = {  # símbolo: (nombre, clase)
    "SPY": ("S&P 500 (ETF)", "Índice"), "AAPL": ("Apple", "Acción"), "MSFT": ("Microsoft", "Acción"), "NVDA": ("Nvidia", "Acción"),
    "JPM": ("JPMorgan", "Acción"), "XOM": ("Exxon Mobil", "Acción"), "FCX": ("Freeport-McMoRan", "Acción minera"),
    "SCCO": ("Southern Copper", "Acción minera"), "EPU": ("Perú (ETF)", "Renta variable global"), "EEM": ("Mercados emergentes (ETF)", "Renta variable global"),
    "TLT": ("Bonos del Tesoro 20+ años (ETF)", "Bonos"),
    "HG=F": ("Cobre (futuro)", "Metales"), "GC=F": ("Oro (futuro)", "Metales"), "SI=F": ("Plata (futuro)", "Metales"),
    "CL=F": ("Petróleo WTI (futuro)", "Energía"), "NG=F": ("Gas natural (futuro)", "Energía"),
    "ZC=F": ("Maíz (futuro)", "Agricultura"), "ZS=F": ("Soya (futuro)", "Agricultura"), "ZW=F": ("Trigo (futuro)", "Agricultura"),
    "KC=F": ("Café (futuro)", "Agricultura"), "CC=F": ("Cacao (futuro)", "Agricultura"), "^IRX": ("Letra del Tesoro 13 sem. (%)", "Tasa"),
}
def ts(s): return int(dt.datetime.strptime(s, "%Y-%m-%d").replace(tzinfo=dt.timezone.utc).timestamp())
def bajar(sim, ini="2024-01-01", fin="2025-01-02"):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.request.quote(sim)}?period1={ts(ini)}&period2={ts(fin)}&interval=1d&events=div,splits"
    for i in range(4):
        try:
            r = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=30))["chart"]["result"][0]
            idx = pd.to_datetime(r["timestamp"], unit="s").normalize()
            ad = r["indicators"].get("adjclose", [{}])[0].get("adjclose") or r["indicators"]["quote"][0]["close"]
            return pd.Series(ad, index=idx, name=sim)
        except Exception as e:
            print("reintento", sim, e); time.sleep(2 + i * 2)
    raise SystemExit("no se pudo bajar " + sim)
if __name__ == "__main__":
    df = pd.concat([bajar(s) for s in ACTIVOS], axis=1)
    df = df[~df.index.duplicated()].sort_index()
    df = df.loc["2024-01-01":"2024-12-31"]
    df.index.name = "fecha"
    ruta = os.path.join(AQUI, "..", "datos", "precios_2024.csv"); os.makedirs(os.path.dirname(ruta), exist_ok=True)
    df.round(4).to_csv(ruta)
    print(df.shape, df.index.min().date(), df.index.max().date()); print(df.isna().sum().to_dict())
