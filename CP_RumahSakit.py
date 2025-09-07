import mysql.connector
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from datetime import datetime
from tabulate import tabulate
import warnings
warnings.filterwarnings('ignore')

# CONNECTION DATABASE
class RumahSakitSystem :
    def __init__ (project):
        try:
            project.connection = mysql.connector.connect(
                host = 'localhost',
                database = 'rumah_Sakit',
                user = 'root',
                password = ''     ### GANTI PASSWORD DATABASE ###
            )
            project.cursor = project.connection.cursor ()
            print (" Koneksi Database berhasil! ")
        except mysql.connector.Error as e:
            print (f" Koneksi Database error: {e}")
            exit ()

    # MAIN MENU
    def menu_utama(project):
        print ("\n" + "|"+"="*50 +"|")
        print ("   🏥 SISTEM MANAJEMEN DATA PASIEN RUMAH SAKIT 🏥   ")
        print ("|"+"="*50 +"|")
        print ("                      MENU UTAMA                     ")
        print ()
        print ("1. Tampilkan Data Pasien")
        print ("2. Statistik Data Pasien")
        print ("3. Visualisasi Data Pasien")
        print ("4. Registrasi Data Pasien Baru")
        print ("5. Cari Data Pasien")
        print ("6. Ubah Data Pasien")
        print ("7. Hapus Data Pasien")
        print ("8. History Data Pasien")
        print ("0. Keluar Aplikasi")
        print ("\n" + "|"+"="*50 +"|")

    # FITUR 1 : READ DATA
    def read_table (project):
        try:
            print ("\n PILIHAN TAMPILAN DATA: ")
            print ("1. Semua Data Pasien")
            print ("2. Filter Berdasarkan Jenis Rawat")
            print ("3. Filter Berdasarkan Jenis Kelamin")
            print ("4. Filter Berdasarkan Jenis Pasien")
            print ("5. Filter Berdasarkan Rentang Umur")

            pilihan = input("\nPilih Opsi (1-5): ")

            if pilihan == "1":
                query ="SELECT * FROM pasien order by pasien_id"
                project.cursor.execute(query)

            elif pilihan == "2":
                print ("\nJenis Rawat:")
                print ("1. Rawat Jalan")
                print ("2. Rawat Inap")
                pilihan_rawat = input ("Pilih (1-2): ")
                jenis_rawat = "Rawat Jalan" if pilihan_rawat =="1" else "Rawat Inap"

                query = "SELECT * FROM pasien Where jenis_rawat = %s order by pasien_id"
                project.cursor.execute (query, (jenis_rawat,))

            elif pilihan == "3":
                print ("\nJenis Kelamin: ")
                print ("1. Laki-laki")
                print ("2. Perempuan")
                pilihan_gender = input ("Pilih (1-2): ")
                jenis_kelamin ="Laki-laki" if pilihan_gender == "1" else "Perempuan"

                query = "SELECT * FROM pasien WHERE jenis_kelamin = %s order by pasien_id"
                project.cursor.execute (query, (jenis_kelamin,))

            elif pilihan == "4":
                print ("\nJenis Pasien: ")
                print ("1. BPJS")
                print ("2. Umum")
                print ("3. Asuransi")
                pilihan_jenis = input ("Pilih (1-3): ")
                jenis_pasien = (
                    "BPJS" if pilihan_jenis == "1" 
                    else "Umum" if pilihan_jenis == "2" 
                    else "Asuransi" if pilihan_jenis == "3" 
                    else None
                    )
                
                query = "SELECT * FROM pasien WHERE jenis_pasien = %s order by pasien_id"
                project.cursor.execute (query, (jenis_pasien,))

            elif pilihan == "5":
                umur_min = int (input("Umur Minimum : "))
                umur_max = int (input("Umur Maksimum: "))

                query = "SELECT * FROM pasien WHERE umur BETWEEN %s and %s order by pasien_id"
                project.cursor.execute (query, (umur_min, umur_max ))

            else:
                print ("Pilihan anda tidak valid, Silahkan dicoba kembali")
                return
            
            results = project.cursor.fetchall ()

            if results:
                headers = ["ID","Nama Pasien","NIK","Umur","Jenis Kelamin","Jenis Rawat","Jenis Pasien","Biaya","Tanggal Masuk","Alamat","No.Telp"]

                format_data = []
                for row in results:
                    row = list (row)
                    try:
                        row [7] = f"Rp {float (row [7]):,.2f}" if row[7] is not None else "Rp 0"
                    except ValueError:
                        row[7] = str(row[7])  
                    format_data.append (row)

                print (f"\n Data Pasien (Total: {len(results)} pasien)")
                print ("="*100)
                print (tabulate (format_data, headers = headers, tablefmt="grid"))
            else:
                print ("\n Tidak ada data yang ditemukan!")

        except mysql.connector.Error as e:
            print (f"Error saat mengambil data: {e}")
        except ValueError:
            print ("Input tidak valid!, Masukkan angka yang benar") 
                
    # FITUR 2 : STATISTIC DATA
    def statistics_data(project):
        try:
            print("\n               STATISTIK DATA PASIEN                   ")
            print("="*55)
            
            #Umur
            query_umur = """
            SELECT 
                AVG(umur) as rata2_umur,
                MIN(umur) as umur_min,
                MAX(umur) as umur_max,
                COUNT(*) as total_pasien
            FROM pasien
            """
            project.cursor.execute(query_umur)
            statistic_umur = project.cursor.fetchone()
            
            # Statistik Biaya
            query_biaya = """
            SELECT 
                AVG(biaya_pengobatan) as rata2_biaya,
                MIN(biaya_pengobatan) as biaya_min,
                MAX(biaya_pengobatan) as biaya_max,
                SUM(biaya_pengobatan) as total_biaya
            FROM pasien
            """
            project.cursor.execute(query_biaya)
            statistic_biaya = project.cursor.fetchone()
            
            # Statistik per kategori
            query_gender = """
            SELECT 
                jenis_kelamin, 
                COUNT(*) as jumlah, 
                AVG(biaya_pengobatan) as rata2_biaya
            FROM pasien 
            GROUP BY jenis_kelamin
            """
            project.cursor.execute(query_gender)
            statistic_gender = project.cursor.fetchall()
            
            query_rawat = """
            SELECT 
                jenis_rawat, 
                COUNT(*) as jumlah, 
                AVG(biaya_pengobatan) as rata2_biaya
            FROM pasien 
            GROUP BY jenis_rawat
            """
            project.cursor.execute(query_rawat)
            statistic_rawat = project.cursor.fetchall()
            
            # Statistics
            print("\n STATISTIK UMUR PASIEN: ")
            print(f"   1. Rata-rata Umur: {statistic_umur[0]:.1f} Tahun")
            print(f"   2. Umur Termuda: {statistic_umur[1]} Tahun")
            print(f"   3. Umur Tertua: {statistic_umur[2]} Tahun")
            print(f"   4. Total Pasien: {statistic_umur[3]} Orang")
            
            print("\n STATISTIK BIAYA PENGOBATAN:")
            print(f"   1. Rata-rata Biaya: Rp {statistic_biaya[0]:,.2f}")
            print(f"   2. Biaya terendah: Rp {statistic_biaya[1]:,.2f}")
            print(f"   3. Biaya tertinggi: Rp {statistic_biaya[2]:,.2f}")
            print(f"   4. Total biaya: Rp {statistic_biaya[3]:,.2f}")
            
            print("\n STATISTIK BERDASARKAN JENIS KELAMIN:")
            for stat in statistic_gender:
                print(f" {stat[0]}: {stat[1]} orang (Rata-rata Biaya: Rp {stat[2]:,.2f})")
            
            print("\n STATISTIK BERDASARKAN JENIS RAWAT:")
            for stat in statistic_rawat:
                print(f" {stat[0]}: {stat[1]} orang (Rata-rata Biaya: Rp {stat[2]:,.2f})")
            
            print("="*55)
                
        except mysql.connector.Error as e:
            print(f" Error saat mengambil Statistics: {e}")

    # FITUR 3 : VISUALISASI DATA
    def visualisasi_data(project):
        try:
            print("\n PILIHAN VISUALISASI DATA:")
            print("1. Pie Chart - Proporsi Jenis Kelamin")
            print("2. Bar Chart - Proporsi Jenis Rawat")
            print("3. Histogram - Distribusi Umur")
            print("4. Histogram - Distribusi Biaya Pengobatan")
            print("5. Tampilkan Semua Visualisasi Data")
            
            pilihan = input("\nPilih visualisasi (1-5): ")
            
            if pilihan == '1' or pilihan == '5':
                project.plot_gender_pie()
            if pilihan == '2' or pilihan == '5':
                project.plot_rawat_bar()
            if pilihan == '3' or pilihan == '5':
                project.plot_age_histogram()
            if pilihan == '4' or pilihan == '5':
                project.plot_cost_histogram()
            if pilihan in ['1', '2', '3', '4', '5']:
                plt.show()
            else:
                print("\n Pilihan tidak valid!")
                
        except Exception as e:
            print(f"\n Error saat membuat visualisasi data: {e}")

    def plot_gender_pie(project):
        query_gender = """
        SELECT 
            jenis_kelamin,
            COUNT(*) 
        FROM pasien
        GROUP BY jenis_kelamin"""
        project.cursor.execute(query_gender)
        results = project.cursor.fetchall()
        
        labels = [row[0] for row in results]
        sizes = [row[1] for row in results]
        colors = ['lightblue', 'lightpink']
        
        plt.figure(figsize=(8, 6))
        plt.pie(sizes, labels=labels, autopct='%1.1f%%', colors=colors, startangle=90)
        plt.title('Proporsi Pasien Berdasarkan Jenis Kelamin', fontsize=14, fontweight='bold')
        plt.axis('equal')

    def plot_rawat_bar(project):
        query_rawat = """
        SELECT 
            jenis_rawat, 
            COUNT(*) 
        FROM pasien
        GROUP BY jenis_rawat"""
        project.cursor.execute(query_rawat)
        results = project.cursor.fetchall()
        
        labels = [row[0] for row in results]
        counts = [row[1] for row in results]
        colors = ['skyblue', 'lightcoral']
        
        plt.figure(figsize=(10, 6))
        bars = plt.bar(labels, counts, color=colors)
        plt.title('Jumlah Pasien Berdasarkan Jenis Rawat', fontsize=14, fontweight='bold')
        plt.xlabel('Jenis Rawat', fontsize=12)
        plt.ylabel('Jumlah Pasien', fontsize=12)
        
        for bar in bars:
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2, height,
                    f'{int(height)}', ha='center', va='bottom')

    def plot_age_histogram(project):
        query_umur = "SELECT umur FROM pasien"
        project.cursor.execute(query_umur)
        ages = [row[0] for row in project.cursor.fetchall()]
        
        plt.figure(figsize=(10, 6))
        plt.hist(ages, bins=10, color='lightgreen', edgecolor='black', alpha=0.7)
        plt.title('Distribusi Umur Pasien', fontsize=14, fontweight='bold')
        plt.xlabel('Umur (tahun)', fontsize=12)
        plt.ylabel('Jumlah Pasien', fontsize=12)
        plt.grid(axis='y', alpha=0.3)

    def plot_cost_histogram(project):
        query_biaya = "SELECT biaya_pengobatan FROM pasien"
        project.cursor.execute(query_biaya)
        costs = [float(row[0]) for row in project.cursor.fetchall()]
        
        plt.figure(figsize=(10, 6))
        plt.hist(costs, bins=10, color='gold', edgecolor='black', alpha=0.7)
        plt.title('Distribusi Biaya Pengobatan', fontsize=14, fontweight='bold')
        plt.xlabel('Biaya Pengobatan (Rp)', fontsize=12)
        plt.ylabel('Jumlah Pasien', fontsize=12)
        plt.ticklabel_format(style='plain', axis='x')
        plt.grid(axis='y', alpha=0.3)

    # FITUR 4 : ADD DATA
    def add_data(project):
        try:
            print ("\n TAMBAH DATA PASIEN BARU")
            print ("="*60)

            nama = input ("Nama Pasien Baru: ").strip()
            if not nama:
                print ("Nama harus diisi, tidak boleh kosong!")
                return
            
            nik = input ("Nomor Identitas (NIK) Pasien Baru: ").strip()
            if not nik:
                print ("Nomor Identitas harus diisi, tidak boleh kosong!")
                return
            
            try:
                umur = int (input ("Umur Pasien Baru: "))
                if umur < 0 or umur > 150:
                    print ("Umur tidak valid, silahkan masukkan ulang")
                    return
            except ValueError:
                print ("Umur harus berupa angka!")
                return
            
            print ("\n Jenis Kelamin Pasien Baru: ")
            print ("1. Laki-laki")
            print ("2. Perempuan")
            pilihan_gender = input ("Pilih opsi (1-2): ")
            if pilihan_gender == "1":
                jenis_kelamin = "Laki-laki"
            elif pilihan_gender == "2":
                jenis_kelamin = "Perempuan"
            else:
                print ("Pilihan Jenis Kelamin tidak valid!")
                return
            
            print ("\n Jenis Rawat: ")
            print ("1. Rawat Jalan")
            print ("2. Rawat Inap")
            pilihan_rawat = input ("Pilih opsi (1-2): ")
            if pilihan_rawat == "1":
                jenis_rawat = "Rawat Jalan"
            elif pilihan_rawat == "2":
                jenis_rawat = "Rawat Inap"
            else:
                print ("Pilihan jenis rawat tidak valid!")
                return
            
            print ("\n Jenis Pasien")
            print ("1. BPJS")
            print ("2. Umum")
            print ("3. Asuransi")
            pilihan_jenis = input ("Pilih (1-3): ")
            if pilihan_jenis == "1":
                jenis_pasien = "BPJS"
            elif pilihan_jenis == "2":
                jenis_pasien = "Umum"
            elif pilihan_jenis == "3":
                jenis_pasien = "Asuransi"
            else:
                print ("Pilihan jenis pasien tidak valid!")
                return

            try:
                biaya = float (input('Biaya Pengobatan (Rp): '))
                if biaya < 0:
                    print ("Biaya tidak boleh negatif!")
                    return
            except ValueError:
                print ("Biaya harus berupa angka!")
                return

            tanggal_masuk = input ("Tanggal Masuk (YYYY-MM-DD): ")
            try:
                datetime.strptime (tanggal_masuk, '%Y-%m-%d')
            except ValueError:
                print ("Format tanggal salah! gunakan format YYYY-MM-DD")
                return
        
            alamat = input ("Alamat: ").strip()
            nomor_telepon = input ("Nomor Telepon :").strip()

             #Tampilkan Hasil
            print (f"\n📋 REGISTRASI DATA PASIEN BARU")
            print ("="*50)
            print(f"   Nama: {nama}")
            print(f"   NIK: {nik}")
            print(f"   Umur: {umur} tahun")
            print(f"   Jenis Kelamin: {jenis_kelamin}")
            print(f"   Jenis Rawat: {jenis_rawat}")
            print(f"   Jenis Pasien: {jenis_pasien}")
            print(f"   Biaya: Rp {biaya:,.2f}")
            print(f"   Tanggal Masuk: {tanggal_masuk}")
            print(f"   Alamat: {alamat}")
            print(f"   Nomor Telepon: {nomor_telepon}")
            print ("="*50)

            save = input ("\nSimpan Data Pasien Baru (y/n): ").lower()
            if save == "y":
                query ="""
                INSERT INTO pasien (nama_pasien, nik, umur, jenis_kelamin, jenis_rawat, jenis_pasien,
                                    biaya_pengobatan, tanggal_masuk, alamat, nomor_telepon)
                VALUES (%s,%s, %s, %s, %s, %s, %s, %s, %s, %s)
                """
                values = (nama, nik, umur, jenis_kelamin, jenis_rawat, jenis_pasien, biaya, tanggal_masuk, alamat, nomor_telepon)

                project.cursor.execute(query, values)
                project.connection.commit ()

                print (" Data pasien baru berhasil ditambahkan!")
            else:
                print ("Data pasien baru gagal disimpan!")
        
        except mysql.connector.Error as e:
            print (f"Error saat menambah data: {e}")

    # FITUR 5 : SEARCH DATA
    def search_data (project):
        try:
            print ("\n CARI DATA PASIEN")
            print ("=" * 60)
            print ("1. Cari Berdasarkan ID")
            print ("2. Cari Berdasarkan Nama")

            pilihan = input ("\n Pilih Opsi (1-2): ")

            if pilihan == "1":
                try:
                    pasien_id = int (input ("Masukkan ID Pasien: " ))
                    query = "SELECT * FROM pasien Where pasien_id = %s "
                    project.cursor.execute(query, (pasien_id,))
                except ValueError:
                    print (" ID yang dimasukkan harus valid!")
                    return
                
            elif pilihan == "2":
                nama = input ("Masukkan Nama Pasien : ")
                query = "SELECT * FROM pasien WHERE nama_pasien LIKE %s"
                project.cursor.execute(query, (f"%{nama}%",))
            else:
                print ("Pilihan Tidak Valid!")
                return
            
            results = project.cursor.fetchall ()

            if results:
                headers = ["ID", "Nama Pasien", "NIK", "Umur", "Jenis Kelamin", "Jenis Rawat", "Jenis Pasien", "Biaya Pengobatan", "Tanggal Masuk", "Alamat", "Nomor Telepon"]

                format_data = []
                for row in results:
                    format_row = list (row)
                    format_row [7] = f"Rp {format_row[7]:,.2f}"
                    format_data.append(format_row)

                print (f"\n Hasil Pencarian Data ({len (results)} Pasien ditemukan): ")
                print ("=" * 150)
                print (tabulate (format_data, headers=headers, tablefmt="grid"))
            else:
                print (" Data tidak ditemukan!")

        except mysql.connector.Error as e:
            print (f"\n Error saat mencari data: {e}")

    # FITUR 6 : UPDATE DATA
    def update_data(project):
        try:
            pasien_id = int(input("Masukkan ID pasien yang akan diupdate: "))

            query = "SELECT * FROM pasien WHERE pasien_id = %s"
            project.cursor.execute(query, (pasien_id,))

            result = project.cursor.fetchone()
            
            if not result:
                print("Pasien dengan ID tersebut tidak ditemukan!")
                return
            
            print(f"\nData pasien saat ini:")
            headers = ['ID', 'Nama','NIK' ,'Umur', 'Jenis Kelamin', 'Jenis Rawat','Jenis Pasien', 'Biaya Pengobatan', 'Tanggal Masuk', 'Alamat', 'Nomor Telepon']
            
            format_result = list(result)
            format_result[7] = f"Rp {format_result[7]:,.2f}"
            print(tabulate([format_result], headers=headers, tablefmt='grid'))
            
            print(f"\n UPDATE DATA PASIEN ")
            print("="*60)
            
            new_nama = input(f"Nama baru [{result[1]}]: ").strip() or result[1]
            
            umur_input = input(f"Umur baru [{result[3]}]: ").strip()
            new_umur = int(umur_input) if umur_input else result[3]
            
            biaya_input = input(f"Biaya baru [{result[7]}]: ").strip()
            new_biaya = float(biaya_input) if biaya_input else result[7]
            
            new_alamat = input(f"Alamat baru [{result[9]}]: ").strip() or result[9]
            new_telp = input(f"Telepon baru [{result[10]}]: ").strip() or result[10]
            
            query_update = """
            UPDATE pasien 
            SET nama_pasien = %s, umur = %s, biaya_pengobatan = %s, alamat = %s, nomor_telepon = %s 
            WHERE pasien_id = %s
            """
            
            project.cursor.execute(query_update, (new_nama, new_umur, new_biaya, new_alamat, new_telp, pasien_id))
            project.connection.commit()
            
            print(" Data pasien berhasil diupdate!")
            
        except ValueError:
            print("\n Input tidak valid!")
        except mysql.connector.Error as e:
            print(f"\nError saat mengupdate data: {e}")
   
    # FITUR 7 : DELETE DATA
    def delete_data(project):
        try:
            pasien_id =int (input ("Masukkan id pasien yang ingin dihapus: "))
          
            query = "SELECT * FROM pasien where pasien_id = %s"
            project.cursor.execute (query, (pasien_id,))
            result = project.cursor.fetchone()

            if not result:
                print ("ID Pasien yang dimasukkan tidak valid!, silahkan masukkan ID Pasien yang benar")
                return
            
            print (f'\n Data Pasien yang akan dihapus: ')
            headers = ["ID", "Nama","NIK", "Umur", "Jenis Kelamin", "Jenis Rawat", "Jenis Pasien", "Biaya Pengobatan", "Tanggal Masuk", "Alamat", "Nomor Telepon"]

            format_data = list (result)
            format_data [7] = f"Rp{format_data [7]:,.2f}"
            print (tabulate ([format_data], headers = headers, tablefmt="grid"))

            confirm = input (f"\n Apa anda yakin ingin menghapus data pasien '{result [1]}'? (ketik 'Ya' untuk konfirmasi): ")

            if confirm == "Ya":
                query_delete = "DELETE FROM pasien WHERE pasien_id = %s"
                project.cursor.execute (query_delete, (pasien_id,))
                project.connection.commit()
                print ("Data pasien berhasil dihapus")
            else:
                print ("Data pasien yang ingin dihapus dibatalkan.")

        except ValueError:
            print (" ID yang dimasukkan harus valid!")
        except mysql.connector.Error as e:
            print (f" Error saat menghapus data: {e}")
    

    # FITUR 8 : HISTORY DATA
    def history_data (project):
        try:
        # --- Tampilkan Semua Data Pasien---
            query_all = """
            SELECT 
                p.nik, 
                p.nama_pasien, 
                COUNT(rm.id_rekam) AS total_kunjungan,
                MAX(rm.tanggal_kunjungan) AS terakhir_berobat
            FROM pasien p
            LEFT JOIN rekam_medis rm ON p.pasien_id = rm.pasien_id
            GROUP BY p.nik, p.nama_pasien
            ORDER BY p.nik;
            """
            project.cursor.execute(query_all)
            all_data = project.cursor.fetchall()

            if all_data:
                headers = ["NIK", "Nama Pasien", "Total Kunjungan", "Terakhir Berobat"]
                print("\nDaftar Pasien yang Tersedia:")
                print(tabulate(all_data, headers=headers, tablefmt="grid"))
            else:
                print("Belum ada data pasien.")
                return
            
            nik =int (input ("\nMasukkan NIK pasien yang ingin dicari: "))

            query = """
            SELECT
                p.nik, 
                p.nama_pasien, 
                COUNT(rm.id_rekam) AS total_kunjungan, 
                MIN(rm.tanggal_kunjungan) AS tanggal_kunjungan_pertama,
                MAX(rm.tanggal_kunjungan) AS tanggal_kunjungan_terakhir,
                SUM(rm.biaya_pengobatan) AS total_biaya
            FROM pasien p
            JOIN rekam_medis rm ON p.pasien_id = rm.pasien_id
            WHERE p.nik = %s
            GROUP BY p.nik, p.nama_pasien;
            """          

            project.cursor.execute (query, (nik,))
            result = project.cursor.fetchone()

            if not result:
                print (" NIK yang dimasukkan tidak valid!, silahkan coba lagi!")
                return
            
            print (f'\n Data Riwayat Kunjungan Pasien : ')
            headers = ["NIK", "Nama Pasien", "Total Kunjungan", "Tanggal Kunjungan Pertama", "Tanggal Kunjungan Terakhir", "Total Biaya"]

            format_data = list (result)
            format_data [5] = f"Rp{format_data [5]:,.2f}"
            print (tabulate ([format_data], headers = headers, tablefmt="grid"))

        except mysql.connector.Error as e:
            print (f" Error saat Mencari data: {e}")

    # FITUR 9 : EXIT PROGRAM
    def exit_program(project):
        if project.connection:
            project.cursor.close()
            project.connection.close()
            print ("Koneksi Database ditutup.")

    # MENU OPTION
    def run(project):
        print(" SELAMAT DATANG DI SISTEM MANAJEMEN PASIEN RUMAH SAKIT")
        
        while True:
            project.menu_utama()
            pilihan = input("\nSilahkan pilih menu (0-8): ").strip()
            
            if pilihan == '1':
                project.read_table()
            elif pilihan == '2':
                project.statistics_data()
            elif pilihan == '3':
                project.visualisasi_data()
            elif pilihan == '4':
                project.add_data()
            elif pilihan == '5':
                project.search_data()
            elif pilihan == '6':
                project.update_data()
            elif pilihan == '7':
                project.delete_data()
            elif pilihan == '8':
                project.history_data()
            elif pilihan == '0':
                print("\n👋 Terima kasih telah menggunakan sistem kami!")
                break
            else:
                print(" Pilihan tidak valid! Silakan pilih 0-8.")
            
            input("\nTekan Enter untuk melanjutkan...")

# RUNNING PROGRAM
if __name__ == "__main__":
    try:
        hospital_system = RumahSakitSystem()
        hospital_system.run()
    except KeyboardInterrupt:
        print("\n\n Program dihentikan oleh user.")
    finally:
        try:
            hospital_system.close_connection()
        except:
            pass