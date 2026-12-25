# prediksi-volume-sampah-tpa

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Lingkungan%20%26%20Sampah-14B8A6?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Peramalan volume sampah harian TPA dengan Prophet (musiman mingguan/tahunan) plus regresor hujan dan hari libur, peringatan kapasitas, dan evaluasi.

![Preview prediksi-volume-sampah-tpa](assets/preview.png)

## Struktur Proyek

```
prediksi-volume-sampah-tpa/
├── .gitignore
├── requirements.txt
├── data/
│   ├── daily_tonnage.csv
├── notebooks/
│   ├── seasonality_check.ipynb
├── src/
│   ├── capacity_alert.py
│   ├── evaluate.py
│   ├── prophet_model.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/prophet_model.py
python src/capacity_alert.py
python src/evaluate.py
```

Notebook eksplorasi ada di `notebooks/seasonality_check.ipynb`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
