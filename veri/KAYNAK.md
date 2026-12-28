# Veri kaynağı

**Divvy Trip History Data**, Şubat 2024, Chicago, ABD.

- Resmî kaynak: https://divvybikes.com/system-data
- Arşiv: https://divvy-tripdata.s3.amazonaws.com/202402-divvy-tripdata.zip
- Veri lisansı: https://divvybikes.com/data-license-agreement

Notebook ilk çalıştırmada arşivi resmî kaynaktan indirir, SHA-256 değerini
denetler ve yalnızca hedef CSV'yi çıkartır. Ham veri teslim arşivine eklenmemiştir.
İndirmenin yapılamadığı bir ortamda ZIP'i bu klasöre elle koyabilirsiniz.

Canlı demo verisi `scripts/producer.py` ile üretilir. Olaylar sentetiktir.
