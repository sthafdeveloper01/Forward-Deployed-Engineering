import pandas as pd

def rekonsiliasi_dokumen(data_sj: dict, data_inv: dict) -> pd.DataFrame:
    df_sj = pd.DataFrame(data_sj["daftar_barang"])
    df_inv = pd.DataFrame(data_inv["daftar_barang"])
    
    # Normalisasi nama barang agar pencocokan lebih akurat
    df_sj["key"] = df_sj["nama_barang"].str.strip().str.lower()
    df_inv["key"] = df_inv["nama_barang"].str.strip().str.lower()
    
    # Gabungkan data Surat Jalan dan Invoice
    merged = pd.merge(
        df_sj[["key", "nama_barang", "kuantitas"]],
        df_inv[["key", "nama_barang", "kuantitas", "harga_satuan"]],
        on="key",
        how="outer",
        suffixes=("_sj", "_inv")
    )
    
    merged["Nama Barang"] = merged["nama_barang_sj"].fillna(merged["nama_barang_inv"])
    merged["Qty Surat Jalan"] = merged["kuantitas_sj"].fillna(0).astype(int)
    merged["Qty Invoice"] = merged["kuantitas_inv"].fillna(0).astype(int)
    merged["Selisih Qty"] = merged["Qty Surat Jalan"] - merged["Qty Invoice"]
    merged["Harga Satuan"] = merged["harga_satuan"].fillna(0)
    merged["Total Tagihan Valid"] = merged["Qty Surat Jalan"] * merged["Harga Satuan"]
    
    # Tandai status untuk Human-in-the-Loop review
    def cek_status(row):
        if row["Selisih Qty"] == 0:
            return "✅ MATCH"
        elif row["Qty Surat Jalan"] < row["Qty Invoice"]:
            return "⚠️ KURANG KIRIM (Hold Bayar)"
        else:
            return "❓ LEBIH KIRIM (Cek Gudang)"
            
    merged["Status"] = merged.apply(cek_status, axis=1)
    
    kolom_akhir = [
        "Nama Barang", "Qty Surat Jalan", "Qty Invoice", 
        "Selisih Qty", "Harga Satuan", "Total Tagihan Valid", "Status"
    ]
    return merged[kolom_akhir]
