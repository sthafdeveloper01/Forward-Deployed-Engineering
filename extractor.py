import os
from google import genai
from google.genai import types
from pydantic import BaseModel, Field
from PIL import Image
from dotenv import load_dotenv

load_dotenv()

class ItemBarang(BaseModel):
    nama_barang: str = Field(description="Nama atau deskripsi barang")
    kuantitas: int = Field(description="Jumlah unit barang")
    harga_satuan: float = Field(default=0.0, description="Harga per unit jika ada (0 jika di Surat Jalan)")

class DokumenLogistik(BaseModel):
    jenis_dokumen: str = Field(description="Jenis dokumen: 'SURAT_JALAN' atau 'INVOICE'")
    nomor_referensi: str = Field(description="Nomor Surat Jalan, Nomor PO, atau Nomor Invoice")
    nama_vendor: str = Field(description="Nama perusahaan pengirim/vendor")
    tanggal: str = Field(description="Tanggal dokumen")
    ada_tanda_tangan: bool = Field(description="True jika terlihat ada tanda tangan/stempel basah")
    daftar_barang: list[ItemBarang]

def ekstrak_dokumen(image: Image.Image) -> dict:
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    
    prompt = """
    Analisis dokumen logistik ini dengan teliti. 
    Ekstrak nomor referensi, nama vendor, tanggal, keberadaan tanda tangan/stempel, 
    serta seluruh daftar barang beserta kuantitas dan harganya (jika tertera).
    """
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=DokumenLogistik,
            temperature=0.1,
        ),
    )
    
    return response.parsed.model_dump()
