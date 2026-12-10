# Open Data PDRD

Standar terbuka untuk representasi data **objek pajak dan retribusi daerah (PDRD)** di Indonesia.

Tujuannya agar setiap vendor sistem pajak daerah wajib menyediakan data objek yang dikelolanya dalam format standar yang terbuka, sehingga pemerintah daerah bisa berpindah vendor tanpa kehilangan data (mengurangi *vendor lock-in*).

> **Status: draf awal.** Isi repo ini masih dalam penyusunan dan belum menjadi acuan resmi.

## Ruang lingkup tahap pertama

Representasi data objek untuk jenis pajak daerah sesuai UU 1/2022 (HKPD):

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

- Pajak Kendaraan Bermotor (PKB) — *dengan prasyarat, lihat di bawah*
- Bea Balik Nama Kendaraan Bermotor (BBNKB) — *dengan prasyarat, lihat di bawah*
- Pajak Alat Berat (PAB)
- Pajak Air Permukaan (PAP)

**Prasyarat PKB/BBNKB.** Data kendaraan dikelola bersama dalam sistem Samsat (Bapenda, Polri, Jasa Raharja). Kewajiban ekspor data objek PKB/BBNKB oleh vendor baru berlaku setelah ada kesepakatan tertulis tentang sistem mana yang menjadi sumber data resmi (*system of record*) dan siapa yang wajib mengekspornya.

> Opsen PKB dan opsen BBNKB (bagian kabupaten/kota) direpresentasikan sebagai atribut pembagian pada objek PKB/BBNKB, bukan objek tersendiri. Opsen Pajak MBLB (bagian provinsi) diperlakukan sama pada objek Pajak MBLB.

## Ruang lingkup tahap kedua: modul penerimaan

Pajak berikut tidak memiliki register objek yang dikelola sistem pemda, sehingga tidak dimasukkan ke model objek. Keduanya akan distandarkan sebagai **data penerimaan** pada tahap kedua:

- **Pajak Bahan Bakar Kendaraan Bermotor (PBBKB)** — dipungut oleh penyedia BBM; yang distandarkan adalah data penyedia/pemungut serta volume dan nilai penyerahan per jenis BBM per periode.
- **Pajak Rokok** — dipungut oleh DJBC bersama cukai lalu dibagi ke provinsi; yang distandarkan adalah data penerimaan dan alokasinya.

Catatan keputusan ada di [`docs/keputusan.md`](docs/keputusan.md).

## Pendekatan

- **Model konseptual** yang netral terhadap format: satu model inti *Objek Pajak* ditambah modul per jenis pajak.
- **Encoding wajib**: JSON yang divalidasi dengan JSON Schema (2020-12), geometri dalam GeoJSON, ekspor massal dalam NDJSON.
- **Paket data**: file ZIP berisi `manifest.json`, satu file NDJSON per modul, dan snapshot daftar kode.
- Mengacu ke standar internasional jika cocok (ISO 19152 LADM, OGC GroundWaterML 2, ISO/TS 5206-1, EITI) dan memakai pengenal resmi Indonesia (NOP, NPWPD, NRKB/nomor rangka/nomor mesin, kode wilayah Kemendagri, kode rekening pendapatan).

## Rencana isi

- `schema/` — JSON Schema model inti dan modul per jenis pajak
- `docs/` — kamus data dan naskah standar
- `codelists/` — daftar kode (CSV)
- `examples/` — contoh paket data
- `validator/` — alat validasi open source
