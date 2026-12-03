# ai-wrapped

**Setahunmu bersama AI, dalam bentuk story yang bisa di-tap.** ai-wrapped mengubah export riwayat chat Claude, ChatGPT, atau Gemini jadi **OBROLAN**, rangkaian slide rekap yang gelap dan bercahaya. Isinya: kapan chat pertamamu, berapa jam kamu ngobrol (estimasi), topik dan proyek teratas, chat terpanjang, ritme harianmu, kata yang paling sering kamu ketik, dan persona. Di akhir ada kartu ringkasan yang bisa disimpan sebagai poster PNG 1080×1920 untuk Story Instagram atau WhatsApp.

[English](README.md)

![Lima slide OBROLAN di layar HP: sampul, menit, topik, ritme, dan kartu ringkasan 1080×1920](docs/demo.jpg)

- **Privat.** Semuanya jalan di komputermu, tanpa akun, tanpa upload, tanpa telemetry. Export-mu tidak pernah keluar dari laptopmu.
- **Bisa tanpa AI.** Satu skrip Python kecil menghitung semuanya dan membuat halamannya.
- **Lebih seru dengan AI.** Agent apa pun (Claude Code, Codex, Gemini CLI, Cursor, Copilot, OpenCode, dll.) bisa menambahkan nama topik yang manusiawi, persona, dan satu kalimat per halaman. Agent hanya membaca **judul** chat dan angka, tidak pernah isi pesanmu. (Gemini My Activity tidak punya judul, jadi di sana "judul" adalah baris pertama prompt pertama tiap chat, maksimal 60 karakter.)
- **Gabung beberapa sumber.** Masukkan export Claude dan ChatGPT bersamaan untuk satu rekap gabungan.

**Demo:** buka [`examples/ai-wrapped.html`](examples/ai-wrapped.html) (bahasa Indonesia, dengan narasi AI) atau [`examples/ai-wrapped.en.html`](examples/ai-wrapped.en.html) (bahasa Inggris, anonim, tanpa AI). Unduh filenya lalu buka di browser. Keduanya dibuat dari export karangan.

## 1. Ambil export-mu

| Sumber | Caranya |
|---|---|
| **Claude** | claude.ai → Settings → Privacy → **Export data** (web atau aplikasi desktop). Link di email kedaluwarsa setelah 24 jam. Akun besar dapat beberapa file zip; pakai semuanya. |
| **ChatGPT** | Settings → Data controls → **Export data**. Bisa makan waktu sampai 7 hari. Pakai zip-nya utuh. |
| **Gemini di Google Workspace** | [Google Takeout](https://takeout.google.com) → pilih **Gemini in Workspace**. Mungkin perlu diizinkan admin. |
| **Gemini pribadi** | [Google Takeout](https://takeout.google.com) → pilih **My Activity** → **Gemini Apps**, format JSON. Tidak ada pengelompokan chat, jadi prompt dengan jeda kurang dari 30 menit digabung jadi satu "chat" perkiraan. |

Tidak perlu di-unzip. Zip, folder, atau satu file `.json` semuanya bisa. Export memori Claude belum didukung.

## 2a. Dengan AI agent (disarankan)

Pasang skill-nya dengan CLI [`skills`](https://github.com/vercel-labs/skills) (Node 22+):

```
npx skills add RiskiManik/ai-wrapped
```

CLI akan menanyakan agent mana yang mau dipasangi. Tambahkan `-g` supaya terpasang untuk semua project. CLI `skills` mengirim telemetry anonim secara default; set `DISABLE_TELEMETRY=1` sebelum perintahnya untuk mematikannya.

**Pasang manual:** salin folder `skills/ai-wrapped` dari repo ini ke folder skill agent-mu:

| Agent | Folder project | Folder user (semua project) |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex, Gemini CLI, GitHub Copilot, OpenCode, Amp, Goose, Cursor, Windsurf | `.agents/skills/` | `~/.agents/skills/` |

```
git clone https://github.com/RiskiManik/ai-wrapped
mkdir -p ~/.claude/skills && cp -r ai-wrapped/skills/ai-wrapped ~/.claude/skills/     # atau ~/.agents/skills/
```

Lalu minta ke agent-mu, misalnya:

> Bikinin AI Wrapped 2026 dari ~/Downloads/claude-export.zip. Nama di sampul "Sari", aku di WIB.

Agent akan menjalankan skrip, mengelompokkan chat jadi topik, menulis kalimat tiap halaman, memeriksa topik sensitif (kesehatan, keuangan, hubungan, dll.) dan bertanya dulu sebelum menampilkannya, lalu memberimu file HTML-nya.

Kalimatnya hangat secara default. Minta versi roast kalau mau lebih sarkas: agent akan menyindir kebiasaanmu lebih keras (ngetik "lanjut" empat puluh kali, satu bab direvisi berbulan-bulan), tapi tetap tidak menyentuh topik sensitif.

**Agent-mu belum mendukung skill?** Tempel ini:

> Unduh https://github.com/RiskiManik/ai-wrapped, baca `skills/ai-wrapped/SKILL.md` dan ikuti persis untuk membuat rekap AI tahunanku dari `<path export-ku>`. Jangan pernah membuka export-ku langsung: baca hanya file `titles.json` dan `stats.json` yang ditulis skripnya.

## 2b. Tanpa AI

Cukup Python 3.8 atau lebih baru. Di Windows, ketik `py -3` di tempat `python3` pada contoh.

```
git clone https://github.com/RiskiManik/ai-wrapped
cd ai-wrapped
python3 skills/ai-wrapped/scripts/wrapped.py ~/Downloads/claude-export.zip --year 2026 --tz +07:00 --name "Sari" --out ai-wrapped.html
```

| Opsi | Arti |
|---|---|
| `EXPORT ...` | satu atau beberapa zip, folder, atau file `.json`; campur sumber = digabung |
| `--year 2026` | tahun yang direkap (default: tahun ini) |
| `--tz +07:00` | selisih jam dari UTC supaya jamnya pas (WIB `+07:00`, WITA `+08:00`, WIT `+09:00`; default: zona komputer) |
| `--lang id` / `--lang en` | bahasa halaman (default: Indonesia) |
| `--name "Sari"` | nama di sampul |
| `--anon` | tanpa nama dan tanpa judul chat di mana pun |
| `--exclude-words a,b` | buang kata-kata ini dari "kata paling sering diketik" |
| `--out file.html` | lokasi file halaman |
| `--titles-out`, `--stats-out`, `--narrative` | file untuk lapisan AI; lihat [skemanya](skills/ai-wrapped/references/schema.md) |

Skrip hanya mencetak satu baris total dan tidak pernah mencetak isi pesanmu.

## 3. Bagikan

Buka `ai-wrapped.html` di browser, lalu tap (atau pakai tombol panah) untuk membalik halaman. Halaman terakhir adalah posternya:

- **Simpan PNG** mengunduh poster 1080×1920.
- **Bagikan** membuka menu share di HP. Di laptop, tombol ini mengunduh PNG; kirim file itu ke HP lalu posting dari sana.
- **Semua slide** menyimpan setiap slide sebagai PNG sendiri (lebar 1080), dengan judul chat disamarkan. Tombol ini memuat library kecil dari cdn.jsdelivr.net saat pertama dipakai, jadi butuh koneksi internet.

**Bagikan PNG-nya, bukan HTML-nya.** File HTML menampilkan judul-judul chat-mu, PNG tidak pernah.

## Cara angkanya dihitung

- **Menit adalah estimasi.** Dalam satu chat, jeda sampai 30 menit antarpesan dihitung sebagai waktu bersama; jeda lebih lama memulai sesi baru, dan tiap sesi dihitung minimal satu menit. Halaman selalu memberi label "estimasi" pada angka ini.
- **Topik tanpa AI** diambil dari kata kunci judul chat. Dengan agent, topiknya jadi kelompok sungguhan ("Skripsi", "Toko kopi"), tapi setiap angka tetap dihitung ulang dari datamu.
- **Kata** hanya menghitung yang *kamu* ketik, tanpa kode yang ditempel, link, angka, dan kata pengisi umum.

Detail: [`skills/ai-wrapped/references/schema.md`](skills/ai-wrapped/references/schema.md).

## Kontribusi

Sumber chat baru, terjemahan, dan perbaikan sangat diterima. Lihat [CONTRIBUTING.md](CONTRIBUTING.md) (bahasa Inggris). Jangan pernah membagikan export asli di issue, termasuk milikmu sendiri.

## Lisensi

[MIT](LICENSE)
