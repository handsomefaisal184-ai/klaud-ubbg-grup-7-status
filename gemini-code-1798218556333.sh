# 1. Masuk ke folder proyek
cd nama-folder-proyek

# 2. Inisialisasi repositori Git lokal
git init

# 3. Atur nama dan email (jika belum pernah diatur di perangkat ini)
git config user.name "Nama Anda"
git config user.email "email-anda@example.com"

# 4. Tambahkan semua file sesuai aturan .gitignore
git add .

# 5. Buat commit pertama
git commit -m "Initial commit: setup project structure"

# 6. Ubah nama branch utama menjadi main dan hubungkan ke GitHub
git branch -M main
git remote add origin https://github.com/USERNAME/REPO-NAME.git

# 7. Kirim kode ke GitHub
git push -u origin main