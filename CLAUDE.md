@AGENTS.md

# Khusus Claude Code

AGENTS.md di atas adalah sumber utama aturan repo. Di bawah ini hanya tambahan untuk sesi Claude Code milik pemilik repo.

## Bahasa
Diskusi dengan pemilik repo dalam Bahasa Indonesia.

## Skill wajib
- **Desain** (arah visual, template, kartu share, polish, review tampilan): pakai skill `impeccable` (`impeccable:impeccable`).
- **Membuat/mengubah `skills/ai-wrapped/SKILL.md`**: pakai skill `skill-creator` (`anthropic-skills:skill-creator`). Hasilnya tetap harus agent-agnostic sesuai standar agentskills.io. Test case ada di `tests/skill-evals/`, workspace hasil uji di `work/skill-eval/`.

## Fase kerja
Kerjakan berurutan. Centang status di sini setiap fase selesai.

- [x] **Fase 0 – Riset.** `docs/research.md`.
- [x] **Fase 1 – Rencana.** `PLAN.md` (disetujui 2026-12-03).
- [x] **Fase 2 – Core.** Parsers, statistik, CLI, test dengan data sintetis.
- [x] **Fase 3 – Template.** Story OBROLAN + poster Canvas, i18n.
- [x] **Fase 4 – Distribusi.** SKILL.md (diuji dengan `skill-creator`), AGENTS.md sebagai sumber utama, README EN + ID, CONTRIBUTING, LICENSE, examples.
- [ ] **Fase 5 – Uji.** Jalankan dengan export asli di `referensi/data` (output ke `work/`). Buat `dev.sh` yang build ulang, screenshot tiap slide dengan Playwright (viewport 390×844), dan tes PNG 1080×1920. Periksa screenshot sendiri dan perbaiki teks terpotong/tumpang tindih. Uji juga apakah SKILL.md bisa diikuti agent lain tanpa konteks percakapan ini. Tambahkan screenshot demo (data sintetis) ke README.

## Kebiasaan kerja
- Setiap perubahan template: jalankan `./dev.sh` (setelah Fase 5 ada), lihat screenshot-nya, baru lapor.
- Repo akan dipublish di `github.com/RiskiManik/ai-wrapped`. Jangan push sebelum diminta.

## Backlog (boleh diubah pemilik)
Sudah dikerjakan di Fase 3: slide "Begadang", bulan teramai vs tersepi, mode tanpa nama, gabung beberapa export. Tersisa:
- Pilihan 3 tema warna untuk kartu share
- Musik latar opsional dengan tombol suara (default mati; ditunda sampai ada audio berlisensi jelas)
