from flask import Flask, render_template, request, redirect, url_for
from flask_mysqldb import MySQL # MySQL kütüphanesini import ettik

# C:\Users\yusuf\DB_Security_App\app.py

from flask import Flask, render_template
from flask_mysqldb import MySQL # MySQL kütüphanesini import ettik

# DB Konfigürasyonu
# Lütfen bu bilgilerin MySQL sunucunuzla ve 'app_user' veritabanınızla eşleştiğinden emin olun.
DB_CONFIG = {
    'host': 'localhost',
    'user': 'app_user',
    'password': 'app_user',
    'database': 'app_user', 
    'port': 3306 
}

# Flask uygulamasını başlat
app = Flask(__name__)

# --- MySQL Konfigürasyonunu Flask uygulamasına ekle ---
app.config['MYSQL_HOST'] = DB_CONFIG['host']
app.config['MYSQL_USER'] = DB_CONFIG['user']
app.config['MYSQL_PASSWORD'] = DB_CONFIG['password']
app.config['MYSQL_DB'] = DB_CONFIG['database']
app.config['MYSQL_PORT'] = DB_CONFIG['port']

# MySQL nesnesini oluştur
mysql = MySQL(app) 
# NOT: Bu aşamada bağlantı kontrolü yapılmaz. Uygulama bir veritabanı işlemi
# yapmaya çalıştığında (örneğin ilk CRUD'da) bağlantı hatası alınır.

# --- ROTALAR (ROUTES) ---

@app.route('/')
def index():
    """
    Ana menü sayfasını gösterir.
    """
    return render_template('index.html')

# --- UYGULAMA BAŞLANGICI ---

if __name__ == '__main__':
    # Uygulamayı çalıştır ve debug modunu aç
    # 0.0.0.0 host'u dış ağdan erişime izin verir (geliştirme için)
    print(f"Uygulama http://{DB_CONFIG['host']}:5000/ adresinde çalışıyor...")
    app.run(debug=True)