from models.model_absensi import Absensi

class AbsensiController:
    """Controller untuk mengurus alur absensi"""
    
    @staticmethod
    def catat_masuk(user_id):
        """Mencatat absen masuk"""
        riwayat_hari_ini = Absensi.get_hari_ini_by_user(user_id)
        if riwayat_hari_ini:
            return False, "Anda sudah melakukan absen masuk hari ini."
            
        success = Absensi.catat_masuk(user_id)
        if success:
            return True, "Berhasil absen masuk."
        else:
            return False, "Gagal absen masuk. Terjadi kesalahan pada database."

    @staticmethod
    def catat_pulang(user_id):
        """Mencatat absen pulang"""
        riwayat_hari_ini = Absensi.get_hari_ini_by_user(user_id)
        if not riwayat_hari_ini:
            return False, "Anda belum absen masuk hari ini."
        if riwayat_hari_ini['jam_pulang']:
            return False, "Anda sudah melakukan absen pulang hari ini."
            
        success = Absensi.catat_pulang(user_id)
        if success:
            return True, "Berhasil absen pulang."
        else:
            return False, "Gagal absen pulang. Terjadi kesalahan."
            
    @staticmethod
    def get_riwayat_mahasiswa(user_id):
        """Mengambil data riwayat absensi mahasiswa tertentu"""
        return Absensi.get_riwayat_by_user(user_id)
        
    @staticmethod
    def get_semua_riwayat():
        """Mengambil seluruh data riwayat absensi (untuk Dosen)"""
        return Absensi.get_semua_riwayat()
