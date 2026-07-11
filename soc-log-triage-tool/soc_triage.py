import os
import csv
import json
from datetime import datetime
from collections import Counter
import requests

LOG_FILE = "sample_wazuh_alerts.json"
THRESHOLD = 2
API_KEY = os.environ.get("ABUSEIPDB_KEY")
REPORT_FILE = f"soc_report_{datetime.now().strftime('%Y%m%d_%H%M')}.csv"


def parse_failed_logins(log_path):
    """
    Wazuh'un alerts.json dosyasını okur (her satır bir JSON alert).
    'authentication fail' geçen kural açıklamalarını yakalayıp kaynak IP'yi çeker.
    """
    failed_ips = []
    with open(log_path, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                alert = json.loads(line)
            except json.JSONDecodeError:
                continue  # bozuk/eksik satırı atla, program çökmesin

            description = alert.get("rule", {}).get("description", "").lower()
            if "authentication fail" in description or "auth fail" in description:
                srcip = alert.get("data", {}).get("srcip")
                if srcip:
                    failed_ips.append(srcip)

    return failed_ips


def find_suspicious_ips(failed_ips, threshold=THRESHOLD):
    counts = Counter(failed_ips)
    return {ip: count for ip, count in counts.items() if count >= threshold}


def check_ip_reputation(ip):
    if not API_KEY:
        fake_scores = {"185.220.101.4": 98, "91.240.118.34": 45}
        return fake_scores.get(ip, 0)

    url = "https://api.abuseipdb.com/api/v2/check"
    headers = {"Key": API_KEY, "Accept": "application/json"}
    params = {"ipAddress": ip, "maxAgeInDays": 90}
    response = requests.get(url, headers=headers, params=params, timeout=5)
    response.raise_for_status()
    return response.json()["data"]["abuseConfidenceScore"]


def risk_label(score):
    if score >= 80:
        return "YÜKSEK"
    if score >= 40:
        return "ORTA"
    return "DÜŞÜK"


def write_report(rows, path):
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["IP", "Basarisiz_Deneme", "Kotu_Niyet_Skoru", "Risk_Seviyesi"])
        writer.writerows(rows)


def main():
    ips = parse_failed_logins(LOG_FILE)
    suspicious = find_suspicious_ips(ips)

    if not suspicious:
        print("Eşiği geçen şüpheli IP bulunamadı.")
        return

    rows = []
    for ip, count in sorted(suspicious.items(), key=lambda x: -x[1]):
        score = check_ip_reputation(ip)
        rows.append([ip, count, score, risk_label(score)])

    write_report(rows, REPORT_FILE)

    print(f"{len(rows)} şüpheli IP bulundu, rapor yazıldı: {REPORT_FILE}\n")
    print(f"{'IP':<20}{'Deneme':<10}{'Skor':<8}{'Risk'}")
    print("-" * 48)
    for ip, count, score, risk in rows:
        print(f"{ip:<20}{count:<10}{score:<8}{risk}")


if __name__ == "__main__":
    main()
