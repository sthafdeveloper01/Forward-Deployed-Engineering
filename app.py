import streamlit as st
from PIL import Image
import io
import pandas as pd
from extractor import ekstrak_dokumen
from reconciler import rekonsiliasi_dokumen

st.set_page_config(page_title="Logistics Doc Reconciler", page_icon="🚚", layout="wide")

st.title("🚚 Automated Delivery Order & Invoice Reconciler")
st.markdown("Unggah foto **Surat Jalan (Bukti Terima Gudang)** dan **Invoice Vendor** untuk mendeteksi selisih kuantitas secara otomatis.")

col1, col2 = st.columns(2)

with col1:
    st.subheader("1. Surat Jalan (Delivery Order)")
    file_sj = st.file_uploader("Upload Gambar Surat Jalan", type=["png", "jpg", "jpeg"], key="sj")
    if file_sj:
        img_sj = Image.open(file_sj)
        st.image(img_sj, caption="Preview Surat Jalan", use_container_width=True)

with col2:
    st.subheader("2. Invoice Vendor")
    file_inv = st.file_uploader("Upload Gambar Invoice", type=["png", "jpg", "jpeg"], key="inv")
    if file_inv:
        img_inv = Image.open(file_inv)
        st.image(img_inv, caption="Preview Invoice", use_container_width=True)

st.divider()

if file_sj and file_inv:
    if st.button("🔍 Jalankan Ekstraksi & Rekonsiliasi", type="primary", use_container_width=True):
        with st.spinner("Membaca dokumen dengan Multimodal AI & mencocokkan data..."):
            try:
                hasil_sj = ekstrak_dokumen(img_sj)
                hasil_inv = ekstrak_dokumen(img_inv)
                
                # Tampilkan ringkasan metadata & validasi tanda tangan
                m1, m2, m3 = st.columns(3)
                m1.metric("Vendor", hasil_sj.get("nama_vendor", "-"))
                m2.metric("No. Surat Jalan", hasil_sj.get("nomor_referensi", "-"))
                ttd_status = "Terverifikasi ✅" if hasil_sj.get("ada_tanda_tangan") else "Tidak Ada TTD ❌"
                m3.metric("Validasi TTD Supir/Gudang", ttd_status)
                
                # Jalankan rekonsiliasi
                df_hasil = rekonsiliasi_dokumen(hasil_sj, hasil_inv)
                
                st.subheader("📊 Hasil Pencocokan (Editable / Human-in-the-Loop)")
                st.caption("Admin dapat mengklik sel pada tabel di bawah untuk koreksi manual sebelum export.")
                edited_df = st.data_editor(df_hasil, use_container_width=True, num_rows="dynamic")
                
                # Fitur Export Excel
                buffer = io.BytesIO()
                with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
                    edited_df.to_excel(writer, index=False, sheet_name="Hasil_Rekonsiliasi")
                
                st.download_button(
                    label="📥 Download Laporan Audit (.xlsx)",
                    data=buffer.getvalue(),
                    file_name=f"Audit_{hasil_sj.get('nomor_referensi', 'Dokumen')}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
                
            except Exception as e:
                st.error(f"Terjadi kesalahan saat memproses dokumen: {e}")
