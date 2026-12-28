# DivvyAkış

**YMH447 Büyük Veri Analitiği · Ankara Üniversitesi**  
Chicago Divvy bisiklet paylaşım ağında talep, sürüş süresi, canlı stok uyarısı ve istasyon bağlantıları.

## Teslim içeriği

| Dosya | İçerik |
| --- | --- |
| [DivvyAkis.ipynb](DivvyAkis.ipynb) | Çalıştırılmış Jupyter Notebook, beş aşamanın kodu ve çıktıları |
| [raporlar/YMH447_On_Rapor.pdf](raporlar/YMH447_On_Rapor.pdf) | Bir sayfalık proje ön raporu |
| [raporlar/YMH447_Final_Rapor.pdf](raporlar/YMH447_Final_Rapor.pdf) | Deney sonuçları, teknik açıklamalar ve kaynakça |
| [scripts/producer.py](scripts/producer.py) | Kafka'ya zaman damgalı sentetik istasyon olayı gönderen üretici |
| [scripts/kafka_baslat.sh](scripts/kafka_baslat.sh) | Yerel Kafka KRaft kurulumu ve başlatma |
| [scripts/spark_jars.py](scripts/spark_jars.py) | Spark/Kafka ve GraphFrames için sabit JVM bağımlılıklarını indiren yardımcı kod |
| [requirements.txt](requirements.txt) | Python paketlerinin sabit sürümleri |
| [veri/KAYNAK.md](veri/KAYNAK.md) | Resmî veri kaynağı ve lisans |

## Kurulum ve çalıştırma

Varsayılan kurulum Linux/macOS veya Windows üzerinde WSL içindir. Python 3.12,
JDK 21, Bash, cURL ve tar gerekir. Python paketleri, Kafka dağıtımı, Maven
bağımlılıkları ve Divvy verisi ilk kurulumda internet üzerinden alınır.
Notebook resmî zip dosyasını indirir ve SHA-256 ile doğrular. Spark yerel
`local[2]` modunda çalışır. Kafka 9092 ve KRaft denetleyicisi 9093 numaralı
portları yerel arayüzde kullanır.

**Terminal 1 — Kafka.** ZIP'i açtıktan sonra proje köküne geçin:

```bash
cd DivvyAkis
java -version
bash scripts/kafka_baslat.sh
```

İlk çalıştırmada Kafka 3.9.1 indirilir. `Kafka Server started` satırı
görününce ikinci terminali açın. Kafka 3.9.1 zaten indirilmişse dağıtımın
mutlak yolunu komutun önüne `KAFKA_DIST=/yol/kafka_2.13-3.9.1` olarak ekleyin.

**Terminal 2 — Jupyter.** Aynı proje kökünde:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m ipykernel install --sys-prefix --name divvyakis --display-name "Python 3 (DivvyAkış)"
python -m notebook DivvyAkis.ipynb
```

Jupyter'de `Python 3 (DivvyAkış)` çekirdeğini seçin. **Kernel → Restart Kernel
and Run All Cells** ile tamamını ya da sunum sırasında hücreleri sırayla
çalıştırın. Producer, canlı demo hücresinden otomatik başlatılır. Notebook
sonunda Spark kapanır. Yeni bir tam çalıştırma için çekirdeği yeniden başlatın.
Kafka'yı ilk terminalde Ctrl+C ile kapatabilirsiniz.

**Komut satırından doğrulama.** Kafka çalışırken ve etkin sanal ortamda:

```bash
jupyter nbconvert --to notebook --execute DivvyAkis.ipynb --ExecutePreprocessor.kernel_name=divvyakis --ExecutePreprocessor.timeout=360 --output DivvyAkis.dogrulama
```

### Çalıştırmada sık karşılaşılan durumlar

- Kafka erişim hatasında ilk terminalde Kafka'nın başlatma satırını ve
  `127.0.0.1:9092` bağlantısını kontrol edin. Haricî Kafka kullanıyorsanız
  Jupyter'i ilgili `DIVVY_KAFKA_BOOTSTRAP` değeriyle başlatın. Konu oluşturma
  yetkisi ve en az bir broker gerekir.
- `JAVA_GATEWAY_EXITED` hatasında JDK sürümünü, varsa `JAVA_HOME` değerini ve Jupyter
  çekirdeğini kontrol edin. Notebook, GraphFrames ve Kafka bağlayıcılarına ait JVM
  bağımlılıklarını ilk açılışta Maven Central'dan indirir.
- İlk veri indirmesinden sonra arşiv yerelde kalır. Doğrulama hatasında eksik veya
  değişmiş ZIP'i silip yeniden indirin. Veri lisansı ve bağlantı `veri/KAYNAK.md`
  dosyasındadır.
- Akış hatasında `.calisma/akis/<çalıştırma-kimliği>/producer.log` incelenebilir.
  Her prova ayrı Kafka konusu kullanır. Checkpoint dosyaları `.calisma` altındadır.

## Jupyter üzerinden sunum akışı

| Yaklaşık süre | Notebook üzerinde gösterilecekler |
| --- | --- |
| 1 dk | Projenin sorusu, Divvy kaynağı ve canlı verinin sentetik oluşu |
| 2 dk | Veri kalite tablosu, RDD `map` ve `reduceByKey`, SQL sayım kontrolü |
| 2 dk | Zamansal eğitim/test bölmesi, medyan referansı, MAE ve üyelik bazlı hata |
| 2 dk | Kafka terminali ve Notebook'ta değişen canlı tablo, Loop uyarıları |
| 2 dk | Altı SQL sorgusu, en yoğun koridor, net çıkış dengesi |
| 2 dk | GraphFrames kenar kuralı, derece ve PageRank, deneyin sınırları |

**Hazırlık.** Sunum öncesi bir tam yeniden çalıştırma yaparak bağımlılıkların
indiğinden emin olun. Sunumda Spark işlemlerini yeniden yürütün ve canlı akış
hücresini açık tutun. Her canlı prova 16 üretim turunda 48 geçerli, 1 hatalı
olay yollar. Pencere saatleri ve mikro parti sayısı çalıştırmaya göre değişebilir.

## Teslimden önce

Final raporu doğrulanmış proje provasını içerir. Sunum gerçekleştiğinde varsa sunumda
ortaya çıkan ek bulguları güncelleyin. Notebook, yardımcı kodlar, kurulum bilgileri ve
raporları tek yüklemede gönderin.
