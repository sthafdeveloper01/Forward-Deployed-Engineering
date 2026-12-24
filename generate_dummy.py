from PIL import Image, ImageDraw

def buat_dokumen_gambar(filename, judul, isi_teks):
    img = Image.new("RGB", (700, 500), color=(255, 255, 255))
    d = ImageDraw.Draw(img)
    
    # Bingkai dokumen
    d.rectangle([20, 20, 680, 480], outline=(0, 0, 0), width=2)
    d.text((40, 40), judul, fill=(0, 0, 0))
    d.line([40, 65, 660, 65], fill=(0, 0, 0), width=1)
    
    y = 90
    for baris in isi_teks:
        d.text((40, y), baris, fill=(20, 20, 20))
        y += 30
        
    img.save(filename)
    print(f"Berhasil membuat {filename}")

# 1. Data Surat Jalan (Barang diterima gudang: Kabel LAN hanya 8 box)
teks_sj = [
    "PT LOGISTIK NUSANTARA JAYA",
    "No. Surat Jalan : SJ-2026-0891",
    "Tanggal         : 24 Desember 2026",
    "----------------------------------------------------------",
    "DAFTAR BARANG DITERIMA:",
    "1. Router Industrial X200      | Qty: 10 Unit",
    "2. Kabel LAN Cat6 (305m)       | Qty: 8 Box   <-- (2 Box rusak/ditolak)",
    "3. Switch Hub 24-Port          | Qty: 5 Unit",
    "----------------------------------------------------------",
    "Diterima Oleh: [TTD & STEMPEL GUDANG VALID]"
]

# 2. Data Invoice Vendor (Vendor menagih 10 box Kabel LAN)
teks_inv = [
    "INVOICE TAGIHAN - PT LOGISTIK NUSANTARA JAYA",
    "No. Invoice     : INV-99210",
    "Ref Surat Jalan : SJ-2026-0891",
    "----------------------------------------------------------",
    "RINCIAN TAGIHAN:",
    "1. Router Industrial X200      | Qty: 10 | Harga: 1500000",
    "2. Kabel LAN Cat6 (305m)       | Qty: 10 | Harga: 850000",
    "3. Switch Hub 24-Port          | Qty: 5  | Harga: 2100000",
    "----------------------------------------------------------",
    "Mohon transfer ke Rek BCA 123456789"
]

if __name__ == "__main__":
    buat_dokumen_gambar("dummy_surat_jalan.png", "SURAT JALAN / DELIVERY ORDER", teks_sj)
    buat_dokumen_gambar("dummy_invoice.png", "COMMERCIAL INVOICE", teks_inv)
