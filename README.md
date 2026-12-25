# prediksi-volume-sampah-tpa

Peramalan volume sampah harian TPA dengan Prophet (musiman mingguan/tahunan) plus regresor hujan dan hari libur, peringatan kapasitas, dan evaluasi.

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
