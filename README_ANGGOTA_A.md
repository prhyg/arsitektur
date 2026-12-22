# Checklist Tugas Anggota A (Maintainer) - Praktikum 2

1. **Setup Lokal & Uji CI**
   - `python3 -m venv .venv && source .venv/bin/activate`
   - `pip install -r requirements-dev.txt`
   - `ruff check .`
   - `pytest -v`

2. **Push Awal ke GitHub (Langkah 3)**
   - Buat repo kosong `robot-kinematics` (Public, tanpa README/.gitignore/license).
   - `git init && git add .`
   - `git commit -m "feat: kinematika maju dan integrasi pose"`
   - `git remote add origin git@github.com:<A>/robot-kinematics.git`
   - `git push -u origin main`
   - Cek tab Actions (Checkpoint 1).

3. **Kolaborator, Ruleset, & Issue (Langkah 4)**
   - Undang Anggota B & C di Settings > Collaborators.
   - Buat ruleset `lindungi-main` (Active, Include default branch, Require PR + 1 approval, Require status checks `test (3.10)` & `test (3.12)`, Block force pushes).
   - Buat Issue #1 (tutup langsung), Issue #2 (assign B), Issue #3 (assign C).

4. **Review & Merge PR (Langkah 6 & 8)**
   - Review PR B (komentar, Approve, merge dengan Create a merge commit, hapus branch).
   - Review PR C setelah CI hijau & konflik selesai, lalu merge.

5. **Rilis v1.0.0 (Langkah 9)**
   - `git switch main && git pull && pytest -q`
   - `git tag -a v1.0.0 -m "robot-kinematics v1.0.0: forward, inverse, saturasi, integrasi pose"`
   - `git push origin v1.0.0`
   - Publish release di GitHub (atau `gh release create v1.0.0 --generate-notes`).
