# 🚀 Panduan Instalasi Conservation Area Carbon Management Optimizer

## Persyaratan Sistem

### Minimum Requirements

- **OS:** Windows 10/11, macOS 10.14+, atau Linux (Ubuntu 20.04+)
- **Python:** 3.8 atau lebih baru
- **RAM:** 2 GB (4 GB direkomendasikan)
- **Storage:** 500 MB ruang kosong
- **Browser:** Chrome, Firefox, Safari, atau Edge (versi terbaru)

### Software yang Dibutuhkan

- Python 3.8+
- pip (Python package manager)
- Git (opsional, untuk clone repository)

---

## Instalasi

### Opsi 1: Instalasi dari ZIP (Paling Mudah)

1. **Download dan Extract**

   ```
   Unzip file conservation-carbon-optimizer.zip
   ```

2. **Buka Terminal/Command Prompt**

   **Windows:**
   - Tekan `Win + R`
   - Ketik `cmd` dan Enter
   - Navigate ke folder:

   ```cmd
   cd C:\path\to\conservation-carbon-optimizer
   ```

   **macOS/Linux:**
   - Buka Terminal
   - Navigate ke folder:

   ```bash
   cd /path/to/conservation-carbon-optimizer
   ```

3. **Install Dependencies**

   ```bash
   pip install -r requirements.txt
   ```

   **Jika ada error**, coba:

   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. **Jalankan Aplikasi**

   ```bash
   streamlit run app.py
   ```

5. **Buka Browser**
   - Aplikasi otomatis membuka di browser
   - Jika tidak, buka: `http://localhost:8501`

### Opsi 2: Instalasi dengan Virtual Environment (Direkomendasikan)

Virtual environment mencegah konflik dengan package Python lain.

1. **Buat Virtual Environment**

   **Windows:**

   ```cmd
   python -m venv venv
   venv\Scripts\activate
   ```

   **macOS/Linux:**

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. **Install Dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Jalankan Aplikasi**

   ```bash
   streamlit run app.py
   ```

4. **Deactivate (setelah selesai)**

   ```bash
   deactivate
   ```

### Opsi 3: Instalasi dari Git (Untuk Developer)

1. **Clone Repository**

   ```bash
   git clone [repository-url]
   cd conservation-carbon-optimizer
   ```

2. **Setup Virtual Environment**

   ```bash
   python -m venv venv
   source venv/bin/activate  # macOS/Linux
   # atau
   venv\Scripts\activate  # Windows
   ```

3. **Install Dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Jalankan**

   ```bash
   streamlit run app.py
   ```

---

## Verifikasi Instalasi

### Test Installation

Jalankan skrip test sederhana:

```bash
python -c "import streamlit; import pandas; import numpy; import folium; import pulp; print('✅ All dependencies installed successfully!')"
```

Jika muncul error, periksa bagian Troubleshooting di bawah.

### Test Aplikasi

1. Jalankan aplikasi
2. Klik tab "Kalkulator Karbon"
3. Klik tombol "🔬 Hitung Karbon" (gunakan nilai default)
4. Jika hasil muncul, instalasi berhasil! ✅

---

## Troubleshooting

### Problem: `pip: command not found`

**Solution:**

- Pastikan Python terinstall dengan benar
- Coba: `python -m pip install -r requirements.txt`
- Atau install pip:

  ```bash
  curl https://bootstrap.pypa.io/get-pip.py -o get-pip.py
  python get-pip.py
  ```

### Problem: `ModuleNotFoundError: No module named 'streamlit'`

**Solution:**

```bash
pip install streamlit --upgrade
```

### Problem: Error saat install `PuLP`

**Solution:**

```bash
# Windows
pip install pulp

# macOS dengan Homebrew
brew install glpk
pip install pulp

# Linux
sudo apt-get install glpk-utils
pip install pulp
```

### Problem: `fpdf` encoding error

**Solution:**

```bash
pip uninstall fpdf
pip install fpdf==1.7.2
```

### Problem: Port 8501 sudah digunakan

**Solution:**

```bash
# Jalankan di port lain
streamlit run app.py --server.port 8502
```

### Problem: Aplikasi lambat/tidak responsif

**Solution:**

1. Tutup tab browser lain
2. Restart aplikasi
3. Cek RAM tersedia (minimal 2 GB)
4. Aktifkan Eco Mode di sidebar

### Problem: Peta tidak muncul

**Solution:**

1. Pastikan koneksi internet aktif (untuk load map tiles)
2. Refresh browser (Ctrl+F5 / Cmd+Shift+R)
3. Coba browser lain

### Problem: Error saat export PDF

**Solution:**

```bash
pip uninstall fpdf
pip install fpdf==1.7.2
```

### Problem: Dependency conflict

**Solution:**

```bash
# Buat virtual environment baru
python -m venv venv_clean
source venv_clean/bin/activate  # atau venv_clean\Scripts\activate
pip install -r requirements.txt
```

---

## Update Aplikasi

### Jika ada versi baru

1. **Backup data Anda** (jika ada)

2. **Update files**
   - Download versi terbaru
   - Extract dan replace file lama

3. **Update dependencies**

   ```bash
   pip install -r requirements.txt --upgrade
   ```

4. **Restart aplikasi**

---

## Konfigurasi Lanjutan

### Mengubah Port Default

Edit file `.streamlit/config.toml` (buat jika belum ada):

```toml
[server]
port = 8502
```

### Mengubah Theme

Edit `.streamlit/config.toml`:

```toml
[theme]
primaryColor = "#2E7D32"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#000000"
```

### Memory Optimization

Jika RAM terbatas, edit `config.py`:

```python
# Kurangi default area
DEFAULT_AREA = 50  # dari 100

# Kurangi default fuel
DEFAULT_FUEL_CONSUMPTION = 500  # dari 1000
```

---

## Deploy ke Production

### Deploy ke Streamlit Cloud (Gratis)

1. **Push ke GitHub**

   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin [your-repo-url]
   git push -u origin main
   ```

2. **Buat akun di** [streamlit.io](https://streamlit.io)

3. **Deploy:**
   - New app → From existing repo
   - Pilih repository Anda
   - File: `app.py`
   - Deploy!

### Deploy ke Server Sendiri

1. **Install di server**

   ```bash
   ssh user@your-server
   cd /var/www
   git clone [repository]
   cd conservation-carbon-optimizer
   pip install -r requirements.txt
   ```

2. **Jalankan sebagai service**

   Buat file `/etc/systemd/system/carbon-optimizer.service`:

   ```ini
   [Unit]
   Description=Conservation Carbon Optimizer
   After=network.target

   [Service]
   User=www-data
   WorkingDirectory=/var/www/conservation-carbon-optimizer
   ExecStart=/usr/bin/streamlit run app.py --server.port=8501
   Restart=always

   [Install]
   WantedBy=multi-user.target
   ```

3. **Start service**

   ```bash
   sudo systemctl start carbon-optimizer
   sudo systemctl enable carbon-optimizer
   ```

4. **Setup Nginx reverse proxy** (opsional)

---

## Uninstall

### Hapus Aplikasi

1. **Deactivate virtual environment** (jika aktif)

   ```bash
   deactivate
   ```

2. **Hapus folder**

   ```bash
   rm -rf conservation-carbon-optimizer
   # atau delete folder manual
   ```

3. **Hapus virtual environment** (jika ada)

   ```bash
   rm -rf venv
   ```

### Hapus Dependencies Global (tidak direkomendasikan)

```bash
pip uninstall streamlit pandas numpy matplotlib folium pulp fpdf openpyxl
```

---

## Bantuan Tambahan

### Logs

Jika ada error, check logs:

```bash
# Jalankan dengan verbose
streamlit run app.py --logger.level=debug
```

### Performance Monitoring

```bash
# Check resource usage
streamlit run app.py --server.enableStaticServing=true
```

### Community Support

Untuk pertanyaan atau masalah:

📧 Email: <cateryatech@proton.me>

---

## Checklist Instalasi

- [ ] Python 3.8+ terinstall
- [ ] pip terinstall
- [ ] Virtual environment dibuat (opsional tapi direkomendasikan)
- [ ] Dependencies terinstall (`pip install -r requirements.txt`)
- [ ] Aplikasi berjalan (`streamlit run app.py`)
- [ ] Browser terbuka di `localhost:8501`
- [ ] Test perhitungan berhasil
- [ ] Peta bisa ditampilkan
- [ ] Export PDF/Excel berfungsi

Jika semua checklist ✅, instalasi berhasil! 🎉

---

**Happy calculating! 🌳**
