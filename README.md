# Kelompok 7 — CI/CD Pipeline to Cloud Run

**Final Project Cloud Computing — Universitas Bina Bangsa Getsempena**

Aplikasi web Flask sederhana untuk mendemonstrasikan CI/CD: setiap push ke branch `main` memicu Cloud Build, membuat Docker image, mengirim image ke Artifact Registry, lalu deploy ke Cloud Run.

## Arsitektur

`GitHub → Cloud Build → Artifact Registry → Cloud Run → Public HTTPS URL`

## Struktur proyek

```text
.
├── app.py
├── templates/
│   └── index.html
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── cloudbuild.yaml
└── README.md
```

## Menjalankan secara lokal

Membutuhkan Python 3.12+.

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python app.py
```

Buka `http://localhost:8080`. Pemeriksaan kesehatan tersedia di `/health`.

## Persiapan Google Cloud

Gunakan project GCP kelompok. Pilih region `asia-southeast2` (Jakarta). Aktifkan billing dan buat budget alert sebelum membuat resource.

Aktifkan API:

```bash
gcloud services enable run.googleapis.com \
  cloudbuild.googleapis.com \
  artifactregistry.googleapis.com \
  iam.googleapis.com
```

Buat repository Docker di Artifact Registry:

```bash
gcloud artifacts repositories create group7-images \
  --repository-format=docker \
  --location=asia-southeast2 \
  --description="Docker images for Group 7 CI/CD project"
```

## Izin IAM untuk Cloud Build

Temukan project number dan email service account Cloud Build:

```bash
PROJECT_NUMBER=$(gcloud projects describe "$(gcloud config get-value project)" --format='value(projectNumber)')
echo "${PROJECT_NUMBER}@cloudbuild.gserviceaccount.com"
```

Berikan role yang diperlukan kepada service account yang dipakai trigger/build:
- `roles/artifactregistry.writer` — push image ke Artifact Registry.
- `roles/run.admin` — deploy/update Cloud Run.
- `roles/iam.serviceAccountUser` pada runtime service account yang dipakai Cloud Run — agar Cloud Build boleh menggunakannya.

Berikan role sekecil mungkin dan jangan gunakan Owner untuk Cloud Build. Jika project memakai service account khusus atau trigger memakai akun berbeda, berikan role kepada akun yang benar. Jangan pernah memasukkan key JSON, password, atau file `.env` ke GitHub.

## Membuat Cloud Build Trigger

1. Di Google Cloud Console, buka **Cloud Build → Triggers**.
2. Hubungkan repository GitHub `klaud-ubbg-grup-7-status`.
3. Buat trigger dengan event **Push to a branch** dan branch `^main$`.
4. Pilih konfigurasi **Cloud Build configuration file** dengan lokasi `/cloudbuild.yaml`.
5. Tambahkan substitutions:
   - `_REGION` = `asia-southeast2`
   - `_REPOSITORY` = `group7-images`
   - `_SERVICE` = `group7-website`
6. Pilih service account build yang sudah diberi izin IAM di atas, lalu simpan.

## Pengujian demo

1. Pastikan build pertama berhasil di Cloud Build.
2. Buka URL HTTPS Cloud Run dan pastikan halaman tampil.
3. Ubah teks pada `templates/index.html`, misalnya ubah `Website Kelompok 7` menjadi `CI/CD BERHASIL - DEMO 2`.
4. Commit dan push ke branch `main`.
5. Tunjukkan trigger baru berjalan di Cloud Build, lalu tunggu status **Success**.
6. Refresh URL Cloud Run. Teks baru harus tampil.
7. Tunjukkan nilai commit pada halaman berubah. Ini membuktikan versi baru sudah ter-deploy.

## Endpoint

- `/` — halaman utama.
- `/health` — health check, mengembalikan JSON `{"status":"ok"}`.

## Catatan keamanan dan biaya

- Layanan dibuat publik untuk kebutuhan demo; jangan letakkan data pribadi atau rahasia di halaman.
- Gunakan HTTPS URL bawaan Cloud Run.
- Atur budget alert dan pantau biaya. Hapus trigger, image, repository, dan service setelah penilaian jika tidak diperlukan lagi.
- Biaya dapat timbul dari penggunaan di luar kuota gratis; periksa Billing dan Pricing Calculator.

## Kontribusi anggota

Isi tabel ini sesuai pekerjaan nyata setiap anggota kelompok sebelum dikumpulkan.

| Anggota | NIM | Kontribusi | Persentase |
|---|---|---|---:|
| Faisal Asmar Khandi | 25210052 | [isi kontribusi nyata] | [isi]% |
| [Nama anggota 2] | [NIM] | [isi kontribusi nyata] | [isi]% |
| [Nama anggota 3] | [NIM] | [isi kontribusi nyata] | [isi]% |
| [Nama anggota 4, jika ada] | [NIM] | [isi kontribusi nyata] | [isi]% |

## Informasi proyek

- Project: CI/CD Pipeline to Cloud Run
- Group: 7
- Repository: `klaud-ubbg-grup-7-status`
- Region: `asia-southeast2`
