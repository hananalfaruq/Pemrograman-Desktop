from models.model_user import User

class AuthController:
    """Controller untuk mengurus proses otentikasi"""
    
    @staticmethod
    def login(username, password):
        """Memverifikasi login pengguna"""
        if not username or not password:
            return None, "Username dan Password tidak boleh kosong"
            
        user = User.login(username, password)
        if user:
            return user, "Login berhasil"
        else:
            return None, "Username atau Password salah"
