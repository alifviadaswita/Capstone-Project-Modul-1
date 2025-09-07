-- Create Database
CREATE DATABASE IF NOT EXISTS rumah_sakit;
USE rumah_sakit;

-- Create table
CREATE TABLE IF NOT EXISTS pasien (
    pasien_id INT AUTO_INCREMENT PRIMARY KEY,
    nama_pasien VARCHAR(100) NOT NULL,
    nik VARCHAR(50) NOT NULL,
    umur INT NOT NULL,
    jenis_kelamin ENUM('Laki-laki', 'Perempuan') NOT NULL,
    jenis_rawat ENUM('Rawat Jalan', 'Rawat Inap') NOT NULL,
    jenis_pasien ENUM ('BPJS', 'Umum', 'Asuransi') NOT NULL,
    biaya_pengobatan DECIMAL(10,2) NOT NULL,
    tanggal_masuk DATE NOT NULL,
    alamat VARCHAR(200),
    nomor_telepon VARCHAR(15)
);

CREATE TABLE rekam_medis (
    id_rekam INT AUTO_INCREMENT PRIMARY KEY,
    pasien_id INT,
    nama_pasien VARCHAR(100) NOT NULL,
    nik VARCHAR(50) NOT NULL,
    tanggal_kunjungan TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    biaya_pengobatan DECIMAL(10,2) NOT NULL, 
    diagnosa TEXT,
    tindakan TEXT,
    resep_obat TEXT
);

/*
INSERT INTO pasien (nik, nama_pasien, umur, jenis_kelamin, jenis_rawat,jenis_pasien, biaya_pengobatan, tanggal_masuk, alamat, nomor_telepon) VALUES
('1000001','Ahmad Wijaya', 45, 'Laki-laki', 'Rawat Inap', 'BPJS',2500000.00, '2024-01-15', 'Jl. Merdeka No. 123', '081234567890'),
('1000002','Siti Nurhaliza', 32, 'Perempuan', 'Rawat Jalan', 'Umum',150000.00, '2024-01-20', 'Jl. Sudirman No. 45', '081298765432'),
('1000003','Budi Santoso', 28, 'Laki-laki', 'Rawat Jalan', 'BPJS',200000.00, '2024-01-22', 'Jl. Gatot Subroto No. 67', '081356789012'),
('1000004','Dewi Sartika', 55, 'Perempuan', 'Rawat Inap', 'Umum',3200000.00, '2024-01-25', 'Jl. Diponegoro No. 89', '081445678901'),
('1000005','Eko Prasetyo', 38, 'Laki-laki', 'Rawat Jalan','BPJS', 175000.00, '2024-02-01', 'Jl. Ahmad Yani No. 12', '081567890123'),
('1000006','Rina Kusuma', 42, 'Perempuan', 'Rawat Inap','Umum', 1800000.00, '2024-02-05', 'Jl. Veteran No. 34', '081678901234'),
('1000007','Joko Widodo', 50, 'Laki-laki', 'Rawat Inap','BPJS', 2800000.00, '2024-02-08', 'Jl. Pancasila No. 56', '081789012345'),
('1000008','Maya Sari', 25, 'Perempuan', 'Rawat Jalan','Umum', 120000.00, '2024-02-10', 'Jl. Kartini No. 78', '081890123456'),
('1000009','Rudi Hartono', 60, 'Laki-laki', 'Rawat Inap','BPJS', 4200000.00, '2024-02-12', 'Jl. Pahlawan No. 90', '081901234567'),
('1000010','Lisa Permata', 35, 'Perempuan', 'Rawat Jalan','Umum', 180000.00, '2024-02-15', 'Jl. Proklamasi No. 23', '081012345678'),
('1000011','Hendra Gunawan', 47, 'Laki-laki', 'Rawat Inap','BPJS', 2100000.00, '2024-02-18', 'Jl. Kemerdekaan No. 45', '081123456789'),
('1000012','Indira Sari', 29, 'Perempuan', 'Rawat Jalan','Umum', 165000.00, '2024-02-20', 'Jl. Hayam Wuruk No. 67', '081234567801'),
('1000013','Bambang Sutrisno', 52, 'Laki-laki', 'Rawat Inap','BPJS', 3500000.00, '2024-02-22', 'Jl. Gajah Mada No. 89', '081345678902'),
('1000014','Sri Wahyuni', 44, 'Perempuan', 'Rawat Jalan','Umum', 195000.00, '2024-02-25', 'Jl. Thamrin No. 12', '081456789013'),
('1000015','Agus Setiawan', 36, 'Laki-laki', 'Rawat Inap', 'BPJS',2200000.00, '2024-02-28', 'Jl. Rasuna Said No. 34', '081567890124'),
('1000001','Ahmad Wijaya', 45, 'Laki-laki', 'Rawat Inap', 'BPJS',2500000.00, '2025-01-15', 'Jl. Merdeka No. 123', '081234567890'),
('1000002','Siti Nurhaliza', 32, 'Perempuan', 'Rawat Jalan', 'Umum',150000.00, '2025-01-20', 'Jl. Sudirman No. 45', '081298765432'),
('1000003','Budi Santoso', 28, 'Laki-laki', 'Rawat Jalan', 'BPJS',200000.00, '2025-01-22', 'Jl. Gatot Subroto No. 67', '081356789012'),
('1000004','Dewi Sartika', 55, 'Perempuan', 'Rawat Inap', 'Umum',3200000.00, '2025-01-25', 'Jl. Diponegoro No. 89', '081445678901'),
('1000005','Eko Prasetyo', 38, 'Laki-laki', 'Rawat Jalan','BPJS', 175000.00, '2025-02-01', 'Jl. Ahmad Yani No. 12', '081567890123'),
('1000006','Rina Kusuma', 42, 'Perempuan', 'Rawat Inap','Umum', 1800000.00, '2025-02-05', 'Jl. Veteran No. 34', '081678901234'),
('1000007','Joko Widodo', 50, 'Laki-laki', 'Rawat Inap','BPJS', 2800000.00, '2025-02-08', 'Jl. Pancasila No. 56', '081789012345'),
('1000008','Maya Sari', 25, 'Perempuan', 'Rawat Jalan','Umum', 120000.00, '2025-02-10', 'Jl. Kartini No. 78', '081890123456'),
('1000009','Rudi Hartono', 60, 'Laki-laki', 'Rawat Inap','BPJS', 4200000.00, '2025-02-12', 'Jl. Pahlawan No. 90', '081901234567'),
('1000010','Lisa Permata', 35, 'Perempuan', 'Rawat Jalan','Umum', 180000.00, '2025-02-15', 'Jl. Proklamasi No. 23', '081012345678'),
('1000011','Hendra Gunawan', 47, 'Laki-laki', 'Rawat Inap','BPJS', 2100000.00, '2025-02-18', 'Jl. Kemerdekaan No. 45', '081123456789'),
('1000012','Indira Sari', 29, 'Perempuan', 'Rawat Jalan','Umum', 165000.00, '2025-02-20', 'Jl. Hayam Wuruk No. 67', '081234567801'),
('1000013','Bambang Sutrisno', 52, 'Laki-laki', 'Rawat Inap','BPJS', 3500000.00, '2025-02-22', 'Jl. Gajah Mada No. 89', '081345678902'),
('1000014','Sri Wahyuni', 44, 'Perempuan', 'Rawat Jalan','Umum', 195000.00, '2025-02-25', 'Jl. Thamrin No. 12', '081456789013'),
('1000015','Agus Setiawan', 36, 'Laki-laki', 'Rawat Inap', 'BPJS',2200000.00, '2025-02-28', 'Jl. Rasuna Said No. 34', '081567890124');


INSERT INTO rekam_medis (pasien_id, nama_pasien, nik, tanggal_kunjungan, biaya_pengobatan, diagnosa, tindakan, resep_obat)
SELECT p.pasien_id, p.nama_pasien, p.nik, p.tanggal_masuk, p.biaya_pengobatan, 
       NULL AS diagnosa, 
       NULL AS tindakan, 
       NULL AS resep_obat
FROM pasien p;

*/


