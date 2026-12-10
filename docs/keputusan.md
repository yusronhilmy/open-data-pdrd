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
- **Status:** disepakati
- **Keputusan:** Modul objek PKB dan BBNKB tetap disusun pada tahap pertama, tetapi kewajiban ekspor oleh vendor baru berlaku setelah ada kesepakatan tertulis tentang sistem sumber data resmi (*system of record*) dan pihak yang wajib mengekspor.
- **Alasan:** data kendaraan dikelola bersama dalam sistem Samsat (Bapenda, Polri, Jasa Raharja); tanpa kejelasan pemilik data, kewajiban ekspor tidak dapat ditegakkan.
