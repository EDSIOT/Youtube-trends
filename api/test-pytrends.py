from pytrends.request import TrendReq

pytrends = TrendReq(hl='fr-FR', tz=60)

try:
    pytrends.build_payload(kw_list=['gaming'], timeframe='now 7-d', geo='FR')
    related = pytrends.related_topics()
    for kw, data in related.items():
        print(f"✅ {kw} — top: {len(data['top']) if data['top'] is not None else 0} lignes, rising: {len(data['rising']) if data['rising'] is not None else 0} lignes")
except Exception as e:
    print(f"❌ Erreur: {e}")