# 🚚 Automated Delivery Order (Surat Jalan) & Invoice Reconciler

> **Forward Deployed Engineering Case Study:** Mengotomatiskan proses pencocokan dokumen pengiriman barang (*Surat Jalan*) dan tagihan (*Invoice*) menggunakan Multimodal LLM dan Python untuk memangkas waktu operasional gudang hingga 85%.

---

## 1. The Business Problem (System Analysis)

Dalam operasional logistik dan *supply chain* skala menengah, proses *Three-Way Matching* (mencocokkan Purchase Order, Surat Jalan dari supir, dan Invoice vendor) masih dilakukan secara manual.

**Pain Points di Lapangan:**
* **Format Dokumen Tidak Standar:** Setiap vendor dan ekspedisi memiliki tata letak Surat Jalan yang berbeda-beda (mulai dari PDF rapi hingga foto kertas lecek bertanda tangan basah dari kamera HP supir).
* **Bottleneck Administrasi:** Staf admin gudang menghabiskan rata-rata **15–20 menit per pengiriman** hanya untuk menyalin nomor resi, kuantitas barang, dan mengecek selisih (*discrepancy*) ke dalam Microsoft Excel.
* **Keterlambatan Pembayaran & Audit:** Kesalahan input manual (*human error*) menyebabkan sengketa tagihan dengan vendor dan menghambat siklus arus kas.

---

## 2. The Solution & Workflow Design

Solusi ini dirancang sebagai aplikasi web ringan (*plug-and-play*) yang langsung menyatu dengan alur kerja staf admin tanpa perlu mengubah sistem ERP lama mereka.

### Alur Kerja Sistem (System Design)
```text
[Foto Surat Jalan / PDF Invoice] 
       │
       ▼
[Streamlit Web UI] ──► Upload Dokumen (Batch / Single)
       │
       ▼
[FastAPI & Extraction Engine] ──► Multimodal LLM (Structured JSON Output)
       │
       ▼
[Reconciliation Logic (Pandas)] ──► Deteksi Selisih Kuantitas & Harga Otomatis
       │
       ▼
[Human-in-the-Loop Review] ──► Validasi Admin & Export ke Excel (.xlsx)
```

### Fitur Utama (MVP)
1. **Multi-Format Document Parsing:** Mengekstrak entitas kunci (`Nomor_Surat_Jalan`, `Tanggal`, `Nama_Vendor`, `Daftar_Barang`, `Qty_Dikirim`, `Status_Tanda_Tangan`) dari gambar maupun PDF.
2. **Automated Discrepancy Flagging:** Sistem otomatis menandai baris barang dengan status `MATCH` atau `MISMATCH` jika jumlah barang yang diterima berbeda dengan tagihan.
3. **One-Click Excel Export:** Menghasilkan laporan siap audit yang langsung bisa diunggah ke sistem akuntansi klien.

---

## 3. Architecture & Technical Trade-offs

Sebagai *Forward Deployed Engineer*, pemilihan teknologi didasarkan pada kecepatan *deployment*, akurasi di kondisi nyata, dan kemudahan pemeliharaan:

* **Mengapa Multimodal LLM daripada OCR Tradisional (Tesseract)?**
  OCR tradisional gagal saat menghadapi dokumen miring, tulisan tangan koreksi di lapangan, atau tabel tanpa garis batas yang jelas. Multimodal LLM memahami konteks tata letak dokumen secara visual dan langsung mengembalikan format JSON yang terstruktur (*Structured Outputs*).
* **Mengapa Streamlit + FastAPI?**
  * **Streamlit** memungkinkan pembuatan antarmuka *Human-in-the-Loop* dalam hitungan jam agar klien bisa langsung menguji dan memberi masukan (*rapid iteration*).
  * **FastAPI** memisahkan logika ekstraksi data dari UI, sehingga siap diintegrasikan langsung ke ERP/Webhook klien di fase produksi berikutnya.
* **Mengapa Validasi Manusia (Human-in-the-Loop) Tetap Dipertahankan?**
  Dalam domain logistik, akurasi 100% adalah syarat mutlak sebelum uang keluar. UI dirancang untuk menyorot bagian yang ragu (*low confidence*) agar admin cukup memeriksa anomali, bukan mengetik ulang semuanya.

---

## 4. Quickstart (Cara Menjalankan Lokal)

Pastikan Python 3.10+ sudah terinstal di sistem Anda.

```bash
# 1. Clone repositori ini
git clone https://github.com
cd logistics-doc-reconciler

# 2. Instal dependencies
pip install -r requirements.txt

# 3. Konfigurasi API Key (Salin dari template)
cp .env.example .env
# Masukkan API Key LLM Anda di dalam file .env

# 4. Jalankan aplikasi
streamlit run app.py
```

---

## 5. Production Roadmap (Next Steps untuk Klien Enterprise)

Jika prototipe ini disetujui klien untuk skala penuh (1.000+ dokumen/hari), berikut rencana pengembangannya:
* **Asynchronous Processing:** Menggunakan Celery + Redis agar pemrosesan ratusan dokumen tidak memblokir antarmuka pengguna.
* **WhatsApp Bot Integration:** Supir logistik cukup memfoto Surat Jalan lewat WhatsApp di lokasi bongkar muat, dan data langsung masuk ke *dashboard* admin.
* **ERP Webhook Connector:** Mengganti proses *export* Excel manual dengan integrasi API langsung ke SAP / Odoo / Accurate.

---
