# Open Data PDRD

Standar terbuka untuk representasi data **pajak dan retribusi daerah (PDRD)** di Indonesia.

> **Status: draf awal.** Isi repo ini masih dalam penyusunan dan belum menjadi acuan resmi.

## Ruang lingkup tahap pertama

Representasi data objek dan data lainnya untuk jenis pajak daerah dan retribusi daerah sesuai UU 1/2022 (HKPD):

### Pajak kabupaten/kota

- PBB-P2
- BPHTB
- PBJT Makanan dan/atau Minuman
- PBJT Tenaga Listrik
- PBJT Jasa Perhotelan
- PBJT Jasa Parkir
- PBJT Jasa Kesenian dan Hiburan
- Pajak Reklame
- Pajak Air Tanah
- Pajak MBLB
- Pajak Sarang Burung Walet

### Pajak provinsi

- Pajak Kendaraan Bermotor (PKB)
- Bea Balik Nama Kendaraan Bermotor (BBNKB)
- Pajak Alat Berat (PAB)
- Pajak Air Permukaan (PAP)

> Opsen PKB dan opsen BBNKB (bagian kabupaten/kota) direpresentasikan sebagai atribut pembagian pada objek PKB/BBNKB, bukan objek tersendiri. Opsen Pajak MBLB (bagian provinsi) diperlakukan sama pada objek Pajak MBLB.

### Retribusi Jasa Umum

- Pelayanan kesehatan
- Pelayanan kebersihan
- Pelayanan parkir di tepi jalan umum
- Pelayanan pasar
- Pengendalian lalu lintas

### Retribusi Jasa Usaha

- Penyediaan tempat kegiatan usaha berupa pasar grosir, pertokoan, dan tempat kegiatan usaha lainnya
- Penyediaan tempat pelelangan ikan, ternak, hasil bumi, dan hasil hutan termasuk fasilitas lainnya dalam lingkungan tempat pelelangan
- Penyediaan tempat khusus parkir di luar badan jalan
- Penyediaan tempat penginapan/pesanggrahan/vila
- Pelayanan rumah pemotongan hewan ternak
- Pelayanan jasa kepelabuhanan
- Pelayanan tempat rekreasi, pariwisata, dan olahraga
- Pelayanan penyeberangan orang atau barang dengan menggunakan kendaraan di air
- Penjualan hasil produksi usaha Pemerintah Daerah
- Pemanfaatan aset Daerah yang tidak mengganggu penyelenggaraan tugas dan fungsi organisasi perangkat Daerah dan/atau optimalisasi aset Daerah dengan tidak mengubah status kepemilikan sesuai dengan ketentuan peraturan perundang-undangan

### Retribusi Perizinan Tertentu

- Persetujuan bangunan gedung
- Penggunaan tenaga kerja asing
- Pengelolaan pertambangan rakyat

## Ruang lingkup tahap kedua: modul penerimaan

Pajak berikut tidak memiliki register objek yang dikelola sistem pemda, sehingga tidak dimasukkan ke model objek. Keduanya akan distandarkan sebagai **data penerimaan** pada tahap kedua:

- **Pajak Bahan Bakar Kendaraan Bermotor (PBBKB)** — dipungut oleh penyedia BBM; yang distandarkan adalah data penyedia/pemungut serta volume dan nilai penyerahan per jenis BBM per periode.
- **Pajak Rokok** — dipungut oleh DJBC bersama cukai lalu dibagi ke provinsi; yang distandarkan adalah data penerimaan dan alokasinya.

Catatan keputusan ada di [`docs/keputusan.md`](docs/keputusan.md).

## Pendekatan

- **Model konseptual** yang netral terhadap format: satu model inti *Objek PDRD* ditambah modul per jenis pajak/retribusi.
- **Encoding wajib**: JSON yang divalidasi dengan JSON Schema (2020-12), geometri dalam GeoJSON, ekspor massal dalam NDJSON.
- **Paket data**: file ZIP berisi `manifest.json`, satu file NDJSON per modul, dan snapshot daftar kode.
- Mengacu ke standar internasional jika cocok (ISO 19152 LADM, OGC GroundWaterML 2, ISO/TS 5206-1, EITI) dan memakai pengenal resmi Indonesia (NOP, NPWPD, NRKB/nomor rangka/nomor mesin, kode wilayah Kemendagri, kode rekening pendapatan).

## Isi repo

| Folder | Isi | Status |
|---|---|---|
| `schema/inti/` | JSON Schema model inti Objek PDRD | draf 0.1 |
| `schema/modul/` | JSON Schema per jenis PDRD | PBB-P2 (draf 0.1); modul lain menyusul |
| `codelists/` | Daftar kode (CSV) | jenis PDRD, bentuk objek, status, peran subjek, skema pengenal, kode SPOP/LSPOP PBB-P2 |
| `docs/` | Kamus data dan catatan keputusan | [`kamus-data.md`](docs/kamus-data.md), [`keputusan.md`](docs/keputusan.md) |
| `examples/` | Contoh data | `objek_pbb_p2.ndjson` |
| `validator/` | Alat validasi | `validasi.py` |

Belum tersedia: skema `manifest.json` dan paket ZIP, serta naskah standar.

## Validasi

```bash
pip install "jsonschema>=4.18"
python3 validator/validasi.py schema/modul/pbb-p2.schema.json examples/objek_pbb_p2.ndjson
```

## Lisensi

- Naskah standar dan dokumentasi (`docs/`, README): [CC BY 4.0](LICENSE-CC-BY-4.0.txt)
- Skema, daftar kode, contoh, dan validator: [Apache-2.0](LICENSE)
