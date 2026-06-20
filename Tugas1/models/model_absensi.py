import sqlite3
from datetime import datetime, date
from database import get_connection

class Absensi:
    """Model untuk Absensi"""
    
    @staticmethod
    def get_hari_ini_by_user(user_id):
        """Mendapatkan data absensi user pada hari ini"""
        conn = get_connection()
        cursor = conn.cursor()
        hari_ini = date.today().isoformat()
        cursor.execute('''
            SELECT * FROM absensi 
            WHERE user_id = ? AND tanggal = ?
        ''', (user_id, hari_ini))
        record = cursor.fetchone()
        conn.close()
        return dict(record) if record else None

    @staticmethod
    def catat_masuk(user_id):
        """Mencatat jam masuk"""
        conn = get_connection()
        cursor = conn.cursor()
        hari_ini = date.today().isoformat()
        waktu_sekarang = datetime.now().strftime('%H:%M:%S')
        
        try:
            cursor.execute('''
                INSERT INTO absensi (user_id, tanggal, jam_masuk, status)
                VALUES (?, ?, ?, 'hadir')
            ''', (user_id, hari_ini, waktu_sekarang))
            conn.commit()
            success = True
        except sqlite3.IntegrityError:
            # Gagal insert, kemungkinan besar karena UNIQUE constraint user_id & tanggal
            success = False
        finally:
            conn.close()
        return success
        
    @staticmethod
    def catat_pulang(user_id):
        """Mencatat jam pulang"""
        conn = get_connection()
        cursor = conn.cursor()
        hari_ini = date.today().isoformat()
        waktu_sekarang = datetime.now().strftime('%H:%M:%S')
        
        cursor.execute('''
            UPDATE absensi 
            SET jam_pulang = ?
            WHERE user_id = ? AND tanggal = ? AND jam_pulang IS NULL
        ''', (waktu_sekarang, user_id, hari_ini))
        
        rows_affected = cursor.rowcount
        conn.commit()
        conn.close()
        return rows_affected > 0

    @staticmethod
    def get_riwayat_by_user(user_id):
        """Mengambil riwayat absensi seorang mahasiswa"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT tanggal, jam_masuk, jam_pulang, status, keterangan 
            FROM absensi 
            WHERE user_id = ?
            ORDER BY tanggal DESC
        ''', (user_id,))
        records = cursor.fetchall()
        conn.close()
        return [dict(r) for r in records]

    @staticmethod
    def get_semua_riwayat():
        """Mengambil semua riwayat absensi untuk dosen"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT a.tanggal, u.nama, a.jam_masuk, a.jam_pulang, a.status, a.keterangan 
            FROM absensi a
            JOIN users u ON a.user_id = u.id
            ORDER BY a.tanggal DESC, u.nama ASC
        ''')
        records = cursor.fetchall()
        conn.close()
        return [dict(r) for r in records]
