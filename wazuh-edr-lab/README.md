# Wazuh EDR Lab — Endpoint Detection & Response

Kişisel home lab ortamında Wazuh SIEM/EDR'i sıfırdan kurup, merkezi güvenlik izleme ve endpoint koruması üzerine uygulamalı çalışma.

## Yapılanlar

- **Wazuh Manager kurulumu** — Ubuntu Server üzerine sıfırdan deploy edildi.
- **Windows endpoint entegrasyonu** — Windows uçları merkezi envanter ve log yönetimine dahil edildi; agent'lar üzerinden log toplama ve inventory takibi sağlandı.
- **Vulnerability Detection modülü** — kurulu yazılımların global CVE veritabanlarıyla çapraz kontrolü etkinleştirildi, sistem üzerinde bilinen zafiyetler tespit edildi.
- **Security Configuration Assessment (SCA)** — kendi sistem üzerinde SCA taraması çalıştırılarak güvenlik skoru elde edildi.
- **Brute-force tespiti** — test kullanıcısı oluşturulup kasıtlı başarısız giriş denemeleri yapıldı, Wazuh'un bu davranışı doğru şekilde alert'e çevirdiğini doğrulandı.
- **Alert izleme** — Wazuh dashboard üzerinden güvenlik uyarıları düzenli olarak incelendi ve analiz edildi.

## Öğrenilenler

Wazuh kurulumunun ötesinde, Linux sistem yönetimi ve kaynak optimizasyonu konusunda pratik deneyim kazanıldı — servis konfigürasyonu, agent-manager iletişimi, ve kaynak kullanımının izlenmesi dahil.

## Sıradaki Adımlar

- **Active Response** — otomatik tepki mekanizmalarının (örn. şüpheli IP'yi otomatik bloklama) devreye alınması
- **File Integrity Monitoring (FIM)** — kritik dosyalardaki değişikliklerin gerçek zamanlı izlenmesi

## İlgili Proje

Bu lab'ın ürettiği alert verisini otomatik tehdit istihbaratıyla zenginleştiren bir triyaj aracı için: [`soc-log-triage-tool`](../soc-log-triage-tool)

---

*Kişisel lab ortamında gerçekleştirilmiştir, kurumsal/canlı bir sistemi temsil etmez.*
