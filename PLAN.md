# PLAN.md — ai-wrapped (Fase 1)

Status: **disetujui pemilik (2026-12-03), "sesuai rekomendasi"**. Keputusan:
1. Daftar slide & skema disetujui.
2. Nama tampil: **OBROLAN**.
3. Judul chat asli tampil di story HTML (file lokal milik pengguna) tetapi **tidak pernah** di poster PNG; `--anon` dan `hide_ids` menyembunyikannya.
4. Poster: **Canvas 2D sendiri** (tanpa html-to-image).
5. Data uji: manifest export Claude baru ada di `referensi/data/claude-history.json`; zip `conversations-000.zip` masih perlu diunduh pemilik.
Rujukan: `CLAUDE.md` (aturan), `PRODUCT.md` (fakta produk), `docs/research.md` (format export & standar skill), `.impeccable/surfaces/skills-ai-wrapped-assets-template-html.md` (kontrak arah desain).

---

## 1. Catatan referensi desain (`referensi/desain`, 14 gambar)

Referensi hanya untuk nuansa, layout, dan ritme. Merek, logo, font, foto, dan klaim di dalamnya **tidak** dipakai.

| # | File | Layout | Hierarki teks | Ritme / peran slide | Background | Elemen UI |
|---|---|---|---|---|---|---|
| R1 | `spotify-wrapper.jpg` | Grid 12 kartu template rekap kelas, portrait | Judul grotesk tebal → daftar 1–5 → teks kecil | Selang-seling terang/gelap: pertanyaan ("Who are the top…?") → daftar ranking | Krem & hitam bergantian, polkadot merah/hitam, coretan garis tangan, busur konsentris, blok catur/belang | Tahun raksasa ber-outline, label nama dalam kotak hitam, strip foto vertikal, kartu ringkasan 2 kolom + angka "menit kebersamaan" |
| R2 | `spotify-wrapper-2.jpg` | Grid 20 slide template | Headline tebal, angka raksasa beraksen lavender | Angka → konteks → tombol share; daftar "most used phrases" bernomor | Hitam/krem, lavender, coretan, bintang, bendera catur | Daftar 1–5 dalam kotak hitam (analog langsung slide **kata paling sering**), angka % raksasa, tombol "Share Story", kolase foto |
| R3 | `spotify-wrapper-3.jpg` | 4 layar story | Judul kecil di atas → angka/daftar masif → 2 baris penjelas → tombol pil | Slide data → slide jeda bercanda ("Age is just a number") | Hitam bergaris diagonal; krem dengan op-art catur | Genre ranking sebagai teks raksasa dalam bar highlight hitam, angka hijau ber-outline, pil "Share this story" |
| R4 | `…14.04.14.jpeg` | Teks tunggal di tengah | Satu kalimat besar 2 baris | **Pembuka**: "Siap-siap, [nama]" | Gelap bergrain, busur blur ungu/hijau atas-bawah | Bar atas: kembali / logo / suara; kiri bawah: "Berikutnya" ↓ |
| R5 | `…14.04.15.jpeg` | Angka di tengah + 2 baris | Angka besar → kalimat → ajakan | Pemanasan sosial ("sekarang giliranmu") | Sama, bola dunia samar | — (klaim jumlah orang: **tidak boleh** kita tiru, tak ada datanya) |
| R6 | `…14.04.15 (1).jpeg` | Teks tengah | Kalimat besar + 1 baris kecil | **Jeda/teaser** sebelum statistik | Gradien blur multiwarna | — |
| R7 | `…14.04.16.jpeg` | Tumpukan tengah | Kata pengantar → angka raksasa → satuan → konteks perbandingan | **Reveal angka utama** (menit) | Gelap + gradien sudut | Angka bercahaya, pil "Bagikan story ini", pil now-playing |
| R8 | `…14.04.16 (1).jpeg` | Teks tengah | Pertanyaan + "Ayo cari tahu." | **Teaser** → reveal di slide berikut | Gelap, cahaya bawah | — |
| R9 | `…14.04.16 (2).jpeg` | Judul → angka → penjelas | Angka 2 digit memenuhi lebar | **Reveal** dengan nada jahil ("wajar kok") | Busur konsentris blur | Tombol share |
| R10 | `…14.04.17.jpeg` | Daftar dengan garis pemisah | #1 putih menonjol, #2–5 warna aksen | Daftar ranking interaktif | Gradien blur | Item bisa diketuk, ikon play |
| R11 | `…14.04.17 (1).jpeg` | Daftar dengan sampul zig-zag | Judul → 5 baris (judul + sub) | Ranking dengan gambar | Gradien pelangi | Badge "TOP 20", share |
| R12 | `…14.04.17 (2).jpeg` | Kalimat tengah, angka inline tebal | Satu kalimat panjang | **Jeda** berisi fakta kecil | Pita gradien atas-bawah | — |
| R13 | `…14.04.18.jpeg` | Kartu carousel + titik halaman | Judul → gelembung foto berukuran sesuai ranking → daftar | Ranking visual | Gelap keunguan | Carousel, kartu berikut mengintip, titik halaman |
| R14 | `…14.04.18 (1).jpeg` | **Kartu share 9:16**: gambar besar atas, 2 kolom daftar, 2 angka besar, footer | Label kecil → daftar 1–5 → angka besar | Penutup | Gradien iridescent + hitam | Logo + URL di footer |

**Pelajaran yang diambil (ritme, bukan gaya):**
1. Satu ide per layar; angka besar selalu ditemani satu kalimat konteks.
2. Pola **teaser → reveal → komentar jahil** menjaga rasa penasaran.
3. Daftar ranking selalu 1–5, #1 paling menonjol.
4. Tombol bagikan muncul di slide data, bukan hanya di akhir.
5. Kartu penutup 9:16 = ringkasan padat 2 kolom + 2 angka besar.
6. Kontrol tetap: kembali, suara, "berikutnya"; tap kanan/kiri.

**Yang ditolak:** latar gelap bergrain + gradien blur neon + grotesk lebar (itu "standar kategori"), logo/merek, klaim sosial ("X juta orang…"), foto artis.

## 2. Arah desain (hasil `impeccable`, dipilih pemilik)

**"Edisi Spesial Akhir Tahun"**: tahunmu bersama AI terbit sebagai satu edisi majalah pop, ditutup **poster sisipan** yang bisa dicopot (kartu share).

- **Material:** kertas glossy putih, tinta proses magenta / kuning / cyan sebagai bidang penuh, teks tinta hitam. Registrasi cetak sedikit meleset di judul besar, halftone, stiker "burst".
- **Sistem:** setiap halaman punya **folio** ("hal. 07") dan nomor edisi; progres story dibaca sebagai nomor halaman. Kata yang diketik pengguna selalu **dalam tanda petik**, terpisah dari suara redaksi. Angka tabular, label menempel di data. Halaman baru **mendorong** halaman lama keluar.
- **Sampul (viewport pertama):** masthead selebar layar, nama pengguna sebagai "bintang sampul", 3–4 *cover lines* berisi angka asli, stiker "BONUS POSTER".
- **Nada:** hangat + sedikit jahil (PRODUCT.md).
- Font dan warna final ditentukan di Fase 3. Font dari jsdelivr (`@fontsource`), dengan fallback system stack.

**Keputusan terbuka: nama tampil (masthead).** Bukan "Wrapped". Repo tetap `ai-wrapped`. Usulan:
1. **OBROLAN**: masthead majalah yang hangat dan sangat Indonesia ("OBROLAN — Edisi Spesial 2026").
2. **PROMPT!**: ringkas, internasional, bergaya masthead pop.
3. **Setahun Ngeprompt**: jahil dan lokal, lebih cocok sebagai judul edisi daripada masthead.

Untuk masthead dalam English (`--lang en`), nama tetap sama. Hanya teks rubrik yang diterjemahkan.

## 3. Daftar slide ("rubrik") + data

`*` = minimum dari CLAUDE.md. Semua angka berasal dari `stats.json`. Kalimat redaksi berasal dari `narrative.json` jika ada, kalau tidak dari template i18n.

| # | Rubrik | Isi | Field data |
|---|---|---|---|
| 1* | **Sampul** | Nama, tahun, cover lines | `user.display_name`, `year`, `totals.conversations`, `topics[0].label`, `persona.title` (teaser), `sources[]` |
| 2* | **Halaman pertama** (chat pertama) | Tanggal, jam, judul chat pertama | `first_chat.{date, time, title}` |
| 3 | Teaser | "Berapa lama kamu ngobrol sama AI tahun ini?" | — |
| 4* | **Laporan utama** | Menit (estimasi) raksasa + total chat/pesan/kata/hari aktif | `totals.{minutes_est, conversations, messages_user, messages_ai, words_user, active_days}` |
| 5* | **Tangga topik** | Ranking topik 1–5 gaya chart | `topics[].{label, count, share}` |
| 6* | **Proyek** | Proyek teratas | `projects[].{label, count}` (kosong → slide dilewati) |
| 7* | **Liputan khusus** (percakapan terpanjang) | Judul + jumlah pesan + tanggal | `longest.{title, messages, words, date}` |
| 8* | **Ritme** | Jam favorit, hari & bulan tersibuk, streak + mini grafik 24 jam | `rhythm.{fav_hour, busiest_weekday, busiest_month, longest_streak, by_hour[24], by_weekday[7], by_month[12]}` |
| 9* | **Kata terpopuler** | 5–10 kata, dalam tanda petik | `top_words[].{word, count}` |
| 10* | **Kuis: kamu tipe apa?** | Persona | `persona.{title, blurb}` (dari narrative, atau persona berbasis aturan) |
| 11* | **Poster sisipan** | Kartu ringkasan + Simpan PNG / Bagikan | ringkasan dari semua rubrik (1 baris per rubrik) |
| B1 | Begadang (backlog) | Chat paling larut | `late_night.{time, date, title}` |
| B2 | Pasang-surut (backlog) | Bulan teramai vs tersepi | `rhythm.by_month` |

Slide tanpa data (mis. `projects` kosong, sumber tanpa jam) **dilewati otomatis**. Template tidak boleh menampilkan slide kosong.

## 4. Skema data

Semua file JSON punya `"schema": "ai-wrapped/<nama>@1"`. Detail lengkap akan ada di `skills/ai-wrapped/references/` (Fase 2) dan `docs/`.

### Format internal (keluaran parser)
```json
{ "id": "…", "source": "claude|chatgpt|gemini-workspace|…", "title": "…",
  "created_at": "ISO-8601 UTC", "project": "nama|null",
  "messages": [{ "role": "user|assistant", "ts": "ISO-8601 UTC|null", "text": "…" }] }
```

### `stats.json` (CLI → template; berisi **angka**, bukan isi chat)
```json
{
  "schema": "ai-wrapped/stats@1",
  "generated_at": "…", "year": 2026, "tz": "+07:00", "lang": "id",
  "sources": [{ "name": "claude", "conversations": 812 }],
  "user": { "display_name": "Sari", "anonymous": false },
  "totals": { "conversations": 0, "messages_user": 0, "messages_ai": 0,
              "words_user": 0, "words_ai": 0, "active_days": 0,
              "minutes_est": 0, "minutes_method": "sessions-v1" },
  "first_chat": { "date": "2026-01-02", "time": "08:14", "title": "…", "id": "…" },
  "longest": { "title": "…", "messages": 0, "words": 0, "date": "…", "id": "…" },
  "late_night": { "time": "03:12", "date": "…", "title": "…", "id": "…" },
  "rhythm": { "fav_hour": 22, "busiest_weekday": 2, "busiest_month": 10,
              "longest_streak": { "days": 0, "start": "…", "end": "…" },
              "by_hour": [24 angka], "by_weekday": [7], "by_month": [12] },
  "topics":   [{ "label": "…", "count": 0, "share": 0.0 }],
  "projects": [{ "label": "…", "count": 0 }],
  "top_words": [{ "word": "…", "count": 0 }],
  "persona": { "id": "night-owl", "title": "…", "blurb": "…", "source": "rules" }
}
```
- **Estimasi menit (`sessions-v1`)**: pesan diurutkan per percakapan. Jeda ≤ 30 menit antarpesan dihitung sebagai waktu aktif. Setiap sesi minimal 1 menit. Ini hanya **estimasi** dan selalu diberi label begitu.
- **Topik tanpa AI**: kata kunci dari judul percakapan setelah stopword ID+EN dibuang. **Kata terpopuler**: dari pesan *user* saja, tanpa stopword, URL, email, angka, token kode, dan kata < 3 huruf. Tersedia `--exclude-words`.
- **Persona tanpa AI**: aturan sederhana dari statistik, misalnya ≥ 30% chat terjadi pukul 22–04 → "Burung Hantu". Teksnya ada di i18n.

### `titles.json` (CLI → agent; input lapisan AI)
```json
{ "schema": "ai-wrapped/titles@1", "year": 2026, "lang": "id",
  "conversations": [{ "id": "…", "title": "…", "date": "…", "messages": 0, "project": "…|null" }] }
```
Hanya judul + metadata, **tanpa isi pesan**, supaya agent tidak perlu membaca chat.

### `narrative.json` (agent → CLI; opsional)
```json
{
  "schema": "ai-wrapped/narrative@1", "lang": "id",
  "topics":   [{ "label": "…", "ids": ["…"] }],
  "projects": [{ "label": "…", "ids": ["…"] }],
  "persona":  { "title": "…", "blurb": "…" },
  "lines":    { "cover": "…", "first_chat": "…", "minutes": "…", "topics": "…",
                "projects": "…", "longest": "…", "rhythm": "…", "words": "…", "persona": "…", "poster": "…" },
  "hide_ids": ["…"],
  "sensitive_reviewed": true
}
```
- CLI memvalidasi skema (stdlib). Field yang tidak dikenal atau salah diabaikan dengan peringatan, lalu dipakai fallback.
- `count` topik/proyek dihitung ulang oleh CLI dari `ids`, supaya angka tetap dari data dan bukan karangan AI.
- `hide_ids`: percakapan yang judulnya tidak boleh tampil (topik sensitif).
- Panjang maksimum per `lines.*` (mis. 140 karakter) divalidasi supaya tidak terpotong di layar.

## 5. Arsitektur

```
skills/ai-wrapped/
  SKILL.md                  # alur agent: jalankan CLI → baca titles.json → tulis narrative.json → render
  references/               # stats.md, narrative.md (skema), privacy.md (aturan topik sensitif)
  scripts/
    wrapped.py              # CLI tunggal (argparse)
    ai_wrapped/
      load.py               # zip / folder / zip bersarang / banyak input → file mentah
      parsers/claude.py, chatgpt.py, gemini_workspace.py   # → format internal
      stats.py              # statistik + estimasi menit + topik/kata/persona berbasis aturan
      narrative.py          # validasi & gabung narrative.json
      render.py             # sisipkan stats + i18n ke template → satu HTML
  assets/
    template.html           # satu file: CSS + JS inline, data di <script type="application/json">
    i18n/id.json, en.json
tests/                      # unittest stdlib, data sintetis (fixtures/)
examples/                   # export sintetis + ai-wrapped.html hasilnya
docs/                       # research.md, schema.md, design.md
```

**CLI** (Python 3.8+, stdlib, offline):
```
py -3 wrapped.py export.zip [export2.zip …] --year 2026 --tz +07:00 --lang id \
   --name "Sari" | --anon  --out ai-wrapped.html \
   [--titles-out titles.json] [--narrative narrative.json] [--stats-out stats.json] [--exclude-words a,b]
```
- Sumber dideteksi dari isi file, bukan nama file. Contoh: `conversations.json` + `chat_messages` → Claude; `mapping` → ChatGPT; `conversation_turns` → Gemini Workspace.
- Gabung beberapa export (backlog) didukung sejak awal karena biayanya kecil: cukup daftar input.
- Ekspor "memori" Claude (folder Markdown) **tidak** didukung sebagai sumber karena tidak punya pesan atau timestamp (lihat research §7c).

**Template:**
- Navigasi: tap kanan/kiri, tombol ←/→, swipe. Folio sebagai indikator progres.
- **Poster digambar dengan Canvas 2D sendiri.** Ini menggantikan html-to-image: tanpa library, jalan offline, dan langsung 1080×1920. Canvas yang sama ditampilkan (diperkecil) di slide terakhir, sehingga yang dilihat sama persis dengan yang diunduh.
- Bagikan: `navigator.share({ files })` bila didukung, kalau tidak, unduh PNG.
- Font dari jsdelivr dengan `font-display: swap`. Kalau CDN gagal, system font tetap jalan. Poster menunggu `document.fonts.ready` dengan timeout.
- `prefers-reduced-motion`: efek dorong halaman jadi potong langsung, tanpa misregistrasi bergerak.
- Musik latar (backlog): default mati. Kalau tidak ada aset audio yang lisensinya jelas, fitur ini ditunda.

**Alur dengan AI (SKILL.md):** `wrapped.py … --titles-out titles.json --stats-out stats.json` → agent membaca `titles.json` (+ `stats.json`) → agent menulis `narrative.json` sesuai skema dan aturan privasi → `wrapped.py … --narrative narrative.json --out ai-wrapped.html`.

**Dev:** `tests` memakai `py -3 -m unittest`. `dev.sh` (Fase 5) membangun `examples/` dan `work/`, lalu menjalankan screenshot Playwright 390×844 dan uji PNG 1080×1920. Playwright hanya dependency dev, tidak dipakai di core.

## 6. Risiko

| Risiko | Dampak | Mitigasi |
|---|---|---|
| Skema export tidak resmi & bisa berubah (research §5–7) | Parser gagal diam-diam | Deteksi berbasis isi, parsing defensif, pesan error jelas + jumlah yang dilewati, fixture per varian |
| Belum ada export Claude/ChatGPT asli di `referensi/data` | Fase 5 tak bisa menguji slide statistik dengan data nyata | Pemilik diminta menyediakan export; sementara uji dengan data sintetis |
| Data sensitif bocor lewat **judul** & **kata terpopuler** (nama orang, penyakit, password) | Privasi | Poster hanya menampilkan field aman; `hide_ids`; `--exclude-words`; filter token mirip rahasia/email/angka panjang; SKILL.md mewajibkan agent meminta persetujuan sebelum menampilkan topik sensitif |
| File HTML berisi judul-judul chat → kalau HTML yang dibagikan (bukan PNG), judul ikut tersebar | Privasi | README & UI menegaskan: bagikan **PNG**, bukan HTML; `--anon` juga menyembunyikan judul |
| Estimasi menit tidak akurat | Kepercayaan | Label "estimasi", metode tertulis di `docs/`, ambang 30 menit bisa diubah via flag |
| Export besar (ratusan MB) | Lambat/memori | Proses per shard/percakapan, simpan hanya yang perlu untuk tahun yang dipilih |
| Teks panjang (nama, judul, terjemahan EN) terpotong di 390px | Tampilan rusak | Batas karakter + `text-wrap: balance`, auto-fit untuk angka; uji screenshot dengan nama/judul ekstrem di Fase 5 |
| Gaya majalah jadi kitsch/penuh sesak | Kualitas desain | Satu fokus per halaman (kontrak desain), finish review `impeccable` |
| Efek misregistrasi menurunkan keterbacaan | Aksesibilitas | Lapisan warna dekoratif `aria-hidden`, teks utama tetap tajam di atasnya; cek kontras |
| CDN jsdelivr gagal | Font/fitur hilang | Tanpa library wajib; system font fallback; poster dengan Canvas native |
| Nama tampil bentrok dengan merek lain | Hukum/identitas | Cek cepat nama sebelum dipakai (Fase 3) |
| HTML dibuat di laptop (CLI/agent), padahal momennya "HP di tangan"; membuka file HTML lokal di Android/iOS itu repot, dan `navigator.share({files})` terutama berguna di HP | Poster tidak sampai ke story | Alur utama: lihat di laptop, **simpan PNG**, kirim ke HP (AirDrop/WA/Drive), lalu posting. Alternatif: pindahkan file HTML ke HP dan buka di browser. Di README, beri tahu bahwa tombol "Bagikan" di laptop akan jatuh ke unduh |
| `python`/`python3` di Windows hanya stub | Pengguna bingung | README: `py -3` di Windows; SKILL.md mencoba `python3`, lalu `python`, lalu `py -3` |

## 7. Usulan perubahan struktur repo

- Tambah `skills/ai-wrapped/references/` sesuai spesifikasi Agent Skills (research §1). Skema detail ditaruh di sana supaya SKILL.md tetap < 500 baris.
- Kode CLI di `scripts/ai_wrapped/` (paket), dengan `scripts/wrapped.py` sebagai entry tipis. Struktur ini lebih mudah dites.
- `PRODUCT.md` dan `.impeccable/` (konfigurasi desain) ikut di-commit.

## 8. Yang perlu diputuskan pemilik

1. Setuju dengan daftar slide & skema di atas?
2. Nama tampil: **OBROLAN**, **PROMPT!**, **Setahun Ngeprompt**, atau usulan lain?
3. Default judul chat di slide 2/7: tampilkan judul asli (dengan `hide_ids`/`--anon`), atau sembunyikan judul kecuali agent sudah meninjau?
4. **Poster: Canvas 2D sendiri atau html-to-image?** CLAUDE.md menyebut "html-to-image atau sejenis".
   - **Canvas 2D sendiri (usulan saya):** tanpa library, jalan offline/saat CDN gagal, dan yang terlihat sama persis dengan yang diunduh. Kekurangannya: gaya poster (halftone, misregistrasi, stiker, pembungkusan teks yang harus dihitung manual) ditulis dua kali, sekali di CSS untuk halaman dan sekali di canvas untuk poster.
   - **html-to-image dari jsdelivr:** satu jalur gaya (CSS). Kekurangannya: butuh CDN (tanpa CDN tidak ada PNG) dan rawan beda hasil antar-browser (font, filter).
5. Bisa menyediakan export Claude (`conversations.json`) atau ChatGPT asli untuk Fase 5?
