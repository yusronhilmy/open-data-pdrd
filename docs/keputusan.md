# Catatan Keputusan

Daftar keputusan desain standar beserta alasannya. Keputusan baru ditambahkan di bawah dengan nomor urut berikutnya.

## K-001 — Format representasi: JSON + JSON Schema

- **Tanggal:** 2026-12-10
- **Status:** disepakati
- **Keputusan:** Encoding wajib adalah JSON yang divalidasi dengan JSON Schema 2020-12, geometri dalam GeoJSON (RFC 7946), dan ekspor massal dalam NDJSON di dalam paket ZIP bermanifest. XML tidak dipakai sebagai format wajib. XBRL tidak dipakai untuk data objek.
- **Alasan:** mudah diterapkan vendor, mendukung struktur bersarang dan data spasial, dan satu skema dapat dipakai untuk file maupun API (OpenAPI 3.1). XBRL dirancang untuk pelaporan fakta keuangan, bukan register objek.

## K-002 — Opsen sebagai atribut, bukan objek

- **Tanggal:** 2026-12-10
- **Status:** disepakati
- **Keputusan:** Opsen PKB, opsen BBNKB, dan opsen Pajak MBLB direpresentasikan sebagai atribut pembagian pada objek induknya.
- **Alasan:** objek pajaknya tetap satu; opsen hanya mengatur pembagian hasil antartingkat pemerintahan.

## K-003 — PBBKB dan Pajak Rokok masuk modul penerimaan (tahap kedua)

- **Tanggal:** 2026-12-10
- **Status:** disepakati
- **Keputusan:** PBBKB dan Pajak Rokok dikeluarkan dari model objek tahap pertama dan distandarkan sebagai data penerimaan pada tahap kedua.
- **Alasan:** PBBKB dipungut oleh penyedia BBM dan objeknya berupa penyerahan BBM; Pajak Rokok dipungut DJBC bersama cukai. Dalam kedua kasus, pemda dan vendornya tidak mengelola register objek, sehingga model objek akan kosong atau artifisial.

## K-004 — Prasyarat sumber data resmi untuk PKB/BBNKB

- **Tanggal:** 2026-12-10
- **Status:** dibatalkan (2026-12-10). PKB dan BBNKB masuk ruang lingkup tahap pertama tanpa prasyarat.
- **Keputusan:** Modul objek PKB dan BBNKB tetap disusun pada tahap pertama, tetapi kewajiban ekspor oleh vendor baru berlaku setelah ada kesepakatan tertulis tentang sistem sumber data resmi (*system of record*) dan pihak yang wajib mengekspor.
- **Alasan:** data kendaraan dikelola bersama dalam sistem Samsat (Bapenda, Polri, Jasa Raharja); tanpa kejelasan pemilik data, kewajiban ekspor tidak dapat ditegakkan.

## K-005 — Nama model inti: Objek PDRD

- **Tanggal:** 2026-12-10
- **Status:** disepakati
- **Keputusan:** Model inti dinamai *Objek PDRD* dan berlaku untuk objek pajak daerah maupun objek retribusi daerah.
- **Alasan:** ruang lingkup mencakup retribusi jasa umum, jasa usaha, dan perizinan tertentu, bukan hanya pajak.

## K-006 — Lisensi

- **Tanggal:** 2026-12-10
- **Status:** disepakati
- **Keputusan:** Naskah standar dan dokumentasi memakai CC BY 4.0. Skema, daftar kode, contoh, dan validator memakai Apache-2.0.
- **Alasan:** CC BY 4.0 lazim untuk dokumen terbuka; Apache-2.0 memberi kebebasan vendor memakai dan memodifikasi skema/kode beserta pemberian hak paten yang eksplisit.

## K-007 — Ruang lingkup "data lainnya"

- **Tanggal:** 2026-12-10
- **Status:** disepakati
- **Keputusan:** Frasa "data objek dan data lainnya" dipertahankan tanpa rincian untuk saat ini. Rincian "data lainnya" ditetapkan kemudian.

## K-008 — `id_objek` berupa UUID; NOP dan pengenal resmi lain di `pengenal`

- **Tanggal:** 2026-12-10
- **Status:** disepakati
- **Keputusan:** `id_objek` adalah kunci teknis permanen berupa UUID (RFC 9562, huruf kecil, format kanonis). UUIDv7 dianjurkan untuk objek baru; versi lain (misalnya v4 yang sudah ada di sistem sumber) tetap sah. NOP (PBB-P2) dan pengenal resmi lain dicatat di `pengenal[]`, bukan dipakai sebagai `id_objek`. Aturan siklus hidup:
  - NOP berubah tanpa perubahan fisik objek (penomoran ulang, pemekaran wilayah, koreksi): `id_objek` tetap; NOP lama disimpan di `pengenal[]` dengan `berlaku_sampai`.
  - Pemecahan/penggabungan bidang: objek hasil mendapat `id_objek` baru dan dihubungkan dengan `relasi_objek`.
  - Pergantian subjek: hanya `subjek[]` yang berubah.
- **Alasan:** NOP dan pengenal resmi lain bisa berubah selama objek masih sama, sehingga tidak cocok sebagai kunci permanen. UUID dapat dibuat tanpa koordinasi pusat, unik secara global (data antarpemda bisa digabung tanpa kunci gabungan), dan tidak membawa makna yang bisa usang. UUIDv7 berurutan menurut waktu sehingga ramah indeks basis data.
- **Konsekuensi:** sistem sumber wajib menyimpan satu kolom UUID per objek dan menerbitkannya sekali (untuk data lama, dibuat saat ekspor pertama lalu disimpan; tidak boleh dibuat ulang di setiap ekspor).
