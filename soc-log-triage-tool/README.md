# SOC Log Triage Tool

Wazuh alert'lerinden başarısız giriş denemelerini otomatik tarayıp, şüpheli IP'leri ücretsiz bir tehdit istihbaratı servisi (AbuseIPDB) ile zenginleştirerek risk skoru üreten bir Python aracı.

## Neden

[Wazuh EDR lab](../wazuh-edr-lab) kapsamında brute-force denemelerini tespit ettikten sonra, her IP'yi elle araştırmanın (Google, WHOIS vs.) gerçek bir SOC ortamında ölçeklenemeyeceğini fark ettim. Bu araç, o triyaj adımını otomatikleştiriyor: analist zamanının en çok tükendiği "bu alert gerçek mi, önemli mi" sorusuna daha hızlı cevap vermeyi hedefliyor.

## Nasıl Çalışır

1. Wazuh'un `alerts.json` çıktısını okur (satır satır JSON formatı)
2. Kural açıklamasında "authentication fail" geçen alert'lerden kaynak IP'yi çıkarır
3. Belirlenen eşiği (varsayılan: 2+) geçen IP'leri "şüpheli" olarak işaretler
4. Her şüpheli IP'yi AbuseIPDB'ye sorgulayıp kötü niyet skoru (0-100) alır
5. Sonucu CSV rapor olarak yazar ve terminale özetler

## Kullanım

```bash
# Demo modu (API key olmadan, örnek verilerle test)
python3 soc_triage.py

# Gerçek mod (AbuseIPDB free tier key ile — günde 1000 sorgu ücretsiz)
export ABUSEIPDB_KEY="senin_api_keyin"
python3 soc_triage.py
```

## Örnek Çıktı

```
IP                  Deneme    Skor    Risk
------------------------------------------------
185.220.101.4       3         98      YÜKSEK
91.240.118.34       2         45      ORTA
```

## Kullanılan Teknolojiler

Python 3, `requests`, `json`, `csv`, `collections.Counter`

## Sıradaki Adımlar

- Slack/e-posta üzerinden otomatik yüksek-risk bildirimi
- VirusTotal ile çoklu kaynak zenginleştirme
- Wazuh Active Response entegrasyonu (yüksek riskli IP'yi otomatik bloklama)
