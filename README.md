# Latihan CI/CD — Automasi Kualitas Kode (Pertemuan 12)

**Mahasiswa:** Gabriel Putra Syahbani Hidayahtullah (E41251254 — Kelas D)

## Ringkasan Pipeline CI
Workflow GitHub Actions (`.github/workflows/ci.yml`) berjalan otomatis pada setiap `push` dan `pull_request` ke branch `main`:
1. **Lint (`ruff check .`)** — memeriksa bug statis, import tak terpakai, dan aturan gaya PEP 8 / Ruff (`E, F, I, N, W`).
2. **Format Check (`black --check .`)** — memastikan pemformatan konsisten (`line-length = 88`).
3. **Test & Coverage Gate (`pytest --cov=. --cov-report=xml --cov-fail-under=80`)** — menjalankan seluruh unit test dan menggagalkan build apabila cakupan kode di bawah **80%**.
4. **Codecov Upload (`codecov/codecov-action@v4`)** — mengunggah `coverage.xml` sebagai status check pada Pull Request menggunakan `CODECOV_TOKEN`.

## Cara Menjalankan Secara Lokal
```bash
python -m venv venv
# Windows: venv\Scripts\activate | Linux/WSL: source venv/bin/activate
pip install -r requirements.txt
pre-commit install
ruff check .
black --check .
pytest --cov=. --cov-report=term-missing --cov-fail-under=80
```

## Threshold Coverage & Branch Protection
- **Minimum Coverage Threshold:** `80%` (`--cov-fail-under=80`, tercapai **100%**)
- **Aturan Branch Protection GitHub (`main`):**
  - Require a pull request before merging
  - Require status checks to pass before merging (`quality`)
  - Require branches to be up to date before merging
  - Do not allow bypassing the above settings
