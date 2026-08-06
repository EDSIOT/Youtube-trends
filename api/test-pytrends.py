from pytrends.request import TrendReq

pytrends = TrendReq(hl='fr-FR', tz=60)

try:
    pytrends.build_payload(kw_list=['gaming'], timeframe='now 7-d', geo='FR')
    df = pytrends.interest_over_time()
    print("✅ interest_over_time OK")
    print(df)
except Exception as e:
    print(f"❌ Erreur: {e}")