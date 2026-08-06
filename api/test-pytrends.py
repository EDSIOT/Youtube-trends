from pytrends.request import TrendReq

pytrends = TrendReq(hl='fr-FR', tz=60)

# Test 1 : tendances quotidiennes pour un pays
try:
    df = pytrends.trending_searches(pn='france')
    print("✅ trending_searches OK")
    print(df.head(10))
except Exception as e:
    print(f"❌ Erreur trending_searches: {e}")