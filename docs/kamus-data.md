# Kamus Data — Objek PDRD (draf 0.1)

Dokumen ini menjelaskan atribut model inti Objek PDRD dan modul PBB-P2. Skema normatif ada di `schema/`. Jika ada perbedaan antara dokumen ini dan skema, skema yang berlaku.

Kata **wajib** berarti atribut harus ada di setiap record. Kata **opsional** berarti diisi jika datanya tersedia di sistem sumber.

## 1. Model inti (`schema/inti/objek-pdrd.schema.json`)

| Atribut | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `id_objek` | UUID | ✅ | Kunci teknis permanen objek: UUID (RFC 9562), huruf kecil, format `8-4-4-4-12`. Diterbitkan sekali, tidak berubah walaupun NOP/pengenal lain berubah, dan tidak boleh dipakai ulang. UUIDv7 dianjurkan untuk objek baru. Lihat K-008. |
| `versi_standar` | teks `MAYOR.MINOR` | ✅ | Versi standar yang dipakai record. Draf ini `0.1`. |
| `jenis_pdrd` | kode | ✅ | Jenis pajak/retribusi. Daftar: `codelists/jenis-pdrd.csv`. |
| `bentuk_objek` | kode | ✅ | Bentuk dasar objek: lahan_bangunan, tempat_usaha, titik_lokasi, kendaraan_alat, layanan, izin, transaksi. Daftar: `codelists/bentuk-objek.csv`. |
| `pemda.kode_wilayah` | kode wilayah | ✅ | Kode provinsi atau kabupaten/kota pengelola (Kepmendagri kode wilayah yang berlaku). |
| `pemda.nama` | teks | | Nama pemda. |
| `pengenal[]` | daftar | ✅ | Pengenal resmi/bisnis objek (NOP, NIB, nomor izin, dan sebagainya), termasuk pengenal lama dengan `berlaku_sampai`. Tepat satu bertanda `utama: true`. Jenis pengenal: `codelists/skema-pengenal.csv`. |
| `nama_objek` | teks | | Nama usaha, gedung, atau lokasi. |
| `lokasi.alamat` | objek | | Jalan, nomor, blok, RT, RW, kode wilayah desa/kelurahan, kode pos, dan alamat satu baris dari sistem sumber. |
| `lokasi.geometri` | GeoJSON | | Point, Polygon, atau MultiPolygon. Koordinat WGS 84, urutan [bujur, lintang] (RFC 7946). |
| `lokasi.sumber_geometri` | kode | | survei, digitasi, geocoding, gps_perangkat, tidak_diketahui. |
| `subjek[]` | daftar | | Referensi ke wajib pajak/wajib retribusi dan perannya (`codelists/peran-subjek.csv`). **Hanya referensi** (misalnya NPWPD atau ID internal). NIK dan identitas pribadi lain tidak dimuat di record objek. |
| `status` | kode | ✅ | aktif, nonaktif, dihapus (`codelists/status-objek.csv`). |
| `berlaku_sejak` | tanggal | | Tanggal objek mulai terdaftar. |
| `berlaku_sampai` | tanggal | wajib jika nonaktif/dihapus | Tanggal objek berakhir. |
| `relasi_objek[]` | daftar | | Hubungan dengan objek lain (dirujuk lewat `id_objek`): induk, anak, pecahan_dari, gabungan_dari, pengganti_dari, diganti_oleh, terkait. |
| `detail` | objek | wajib di modul | Atribut khusus per jenis PDRD, ditentukan skema modul. |
| `metadata.diperbarui_pada` | tanggal-waktu | ✅ | Waktu perubahan terakhir record di sistem sumber. |
| `metadata.dibuat_pada` | tanggal-waktu | | Waktu record dibuat. |
| `metadata.sistem_sumber` | teks | | Nama dan versi sistem asal. |
| `ekstensi` | objek | | Atribut tambahan di luar standar. Setiap kunci berawalan `x_`. |

Atribut di luar daftar ini tidak diperbolehkan. Tambahan vendor masuk ke `ekstensi`.

## 2. Modul PBB-P2 (`schema/modul/pbb-p2.schema.json`)

Ketentuan tambahan terhadap model inti:
- `jenis_pdrd` = `PBB_P2`, `bentuk_objek` = `lahan_bangunan`.
- Pengenal utama wajib berskema `NOP`. `id_objek` tetap UUID, bukan NOP.
- Jika NOP berubah tanpa perubahan fisik objek (penomoran ulang, pemekaran wilayah, koreksi), `id_objek` tetap. NOP baru menjadi pengenal utama dan `detail.nop`; NOP lama tetap di `pengenal[]` dengan `utama: false` dan `berlaku_sampai`.
- Jika bidang dipecah atau digabung, objek hasilnya adalah objek baru dengan `id_objek` baru dan `relasi_objek` `pecahan_dari`/`gabungan_dari`. Objek asal berstatus `dihapus` dengan relasi `diganti_oleh`.
- Pergantian pemilik (mutasi subjek) hanya mengubah `subjek[]`; `id_objek` dan NOP tetap.

| Atribut (`detail.…`) | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `nop` | 18 digit | ✅ | Provinsi(2), kab/kota(2), kecamatan(3), desa/kelurahan(3), blok(3), nomor urut(4), kode khusus(1). Ditulis tanpa titik/strip. |
| `nop_bersama` | 18 digit | | NOP induk untuk objek bersama (satuan rumah susun/apartemen). |
| `nib` | 14 digit | | Nomor Identifikasi Bidang ATR/BPN, jika sudah dipadankan. |
| `jenis_tanah` | kode | ✅ | 1 tanah dan bangunan, 2 kavling siap bangun, 3 tanah kosong, 4 fasilitas umum. |
| `bumi.luas_m2` | angka | ✅ | Luas bumi (m²). |
| `bumi.kode_znt` | teks | | Kode Zona Nilai Tanah. |
| `bangunan[]` | daftar | | Satu entri per bangunan (LSPOP). |
| `bangunan[].nomor_bangunan` | bilangan bulat | ✅ | Nomor urut bangunan dalam NOP. |
| `bangunan[].jpb` | kode 01–16 | ✅ | Jenis Penggunaan Bangunan (`codelists/pbb-p2/jpb.csv`). |
| `bangunan[].luas_m2` | angka | ✅ | Luas bangunan (m²). |
| `bangunan[].jumlah_lantai`, `tahun_dibangun`, `tahun_direnovasi`, `daya_listrik_watt` | bilangan bulat | | |
| `bangunan[].kondisi`, `konstruksi`, `atap`, `dinding`, `lantai`, `langit_langit` | kode | | Kode LSPOP, lihat `codelists/pbb-p2/`. |
| `bangunan[].fasilitas[]` | daftar | | Kode fasilitas, jumlah, satuan. Daftar kode fasilitas menyusul. |
| `penilaian[]` | daftar | | Per tahun pajak: kelas bumi/bangunan, NJOP per m², NJOP bumi, NJOP bangunan (Rupiah). |

## 3. Hal yang masih terbuka

- ⚠️ Kode SPOP/LSPOP (jenis tanah, JPB, material bangunan) disusun dari struktur SISMIOP yang umum dipakai. Perlu dicocokkan dengan formulir resmi dan praktik pemda.
- ⚠️ Kolom kode rekening pendapatan belum diisi di `codelists/jenis-pdrd.csv`. Perlu diambil dari Kepmendagri pemutakhiran kode rekening yang berlaku.
- Daftar kode fasilitas bangunan PBB-P2 belum disusun.
- Kode `jenis_pdrd` untuk retribusi adalah usulan dan dapat berubah.
- Skema `manifest.json` dan struktur paket ZIP belum disusun.
