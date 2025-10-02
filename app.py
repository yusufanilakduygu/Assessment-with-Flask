# C:\Users\yusuf\DB_Security_App\app.py

from flask import Flask, render_template, request, redirect, url_for, flash
from flask_mysqldb import MySQL 
import MySQLdb.cursors # Bu, verileri dictionary formatında almak için faydalı olabilir, ancak şimdilik fetchall listesini kullanacağız

# DB Konfigürasyonu (Daha Önceki Adımdaki gibi)
DB_CONFIG = {
    'host': 'localhost',
    'user': 'app_user',
    'password': 'app_user',
    'database': 'app_data', 
    'port': 3306 
}

app = Flask(__name__)
# Flash mesajları için gizli anahtar (secret key) zorunludur.
app.secret_key = 'your_super_secret_key_here' # Bunu güvenli bir değerle değiştirin

# MySQL Konfigürasyonu
app.config['MYSQL_HOST'] = DB_CONFIG['host']
app.config['MYSQL_USER'] = DB_CONFIG['user']
app.config['MYSQL_PASSWORD'] = DB_CONFIG['password']
app.config['MYSQL_DB'] = DB_CONFIG['database']
app.config['MYSQL_PORT'] = DB_CONFIG['port']

mysql = MySQL(app) 

# --- ROTA: Ana Menü ---
@app.route('/')
def index():
    return render_template('index.html')

# --- ROTA: Tüm Bağlantıları Listeleme ve Yeni Bağlantı Ekleme (CREATE & READ) ---
@app.route('/connections', methods=['GET', 'POST'])
def connections():
    cursor = mysql.connection.cursor()

    if request.method == 'POST':
        # Yeni Bağlantı Ekleme (CREATE)
        details = request.form
        DB_CON_NAME = details['DB_CON_NAME']
        DB_TYPE = details['DB_TYPE']
        DB_SERVER_IP = details['DB_SERVER_IP']
        DB_SERVICE_NAME = details['DB_SERVICE_NAME']
        DB_PORT = details['DB_PORT']
        DB_USERNAME = details['DB_USERNAME']
        DB_PASSWORD = details['DB_PASSWORD']
        
        try:
            # SQL Sorgusu (Sütun adlarını sizin şemanıza göre güncelledik)
            sql = "INSERT INTO app_db(DB_CON_NAME, DB_TYPE, DB_SERVER_IP, DB_SERVICE_NAME, DB_PORT, DB_USERNAME, DB_PASSWORD) VALUES(%s, %s, %s, %s, %s, %s, %s)"
            cursor.execute(sql, (DB_CON_NAME, DB_TYPE, DB_SERVER_IP, DB_SERVICE_NAME, DB_PORT, DB_USERNAME, DB_PASSWORD))
            mysql.connection.commit()
            flash('Database Connection Added Successfully!', 'success')
        except Exception as e:
            mysql.connection.rollback()
            flash(f'Error adding connection: {e}', 'error')
        
        cursor.close()
        return redirect(url_for('connections')) # Ekleme sonrası listeleme sayfasına yönlendir

    # Bağlantıları Listeleme (READ)
    cursor.execute("SELECT DB_KEY, DB_CON_NAME, DB_TYPE, DB_SERVER_IP, DB_PORT, DB_USERNAME FROM app_db ORDER BY DB_KEY DESC")
    data = cursor.fetchall()
    cursor.close()
    
    return render_template('connections.html', connections=data) 

# --- ROTA: Bağlantı Silme (DELETE) ---
@app.route('/delete_connection/<string:id>', methods=['POST'])
def delete_connection(id):
    cursor = mysql.connection.cursor()
    try:
        cursor.execute("DELETE FROM app_db WHERE DB_KEY = %s", (id,))
        mysql.connection.commit()
        flash('Connection Deleted Successfully!', 'success')
    except Exception as e:
        mysql.connection.rollback()
        flash(f'Error deleting connection: {e}', 'error')

    cursor.close()
    return redirect(url_for('connections'))

# --- ROTA: Bağlantı Düzenleme (UPDATE) ---
@app.route('/edit_connection/<string:id>', methods=['GET', 'POST'])
def edit_connection(id):
    cursor = mysql.connection.cursor()
    
    if request.method == 'POST':
        # UPDATE işlemi
        details = request.form
        DB_CON_NAME = details['DB_CON_NAME']
        DB_TYPE = details['DB_TYPE']
        DB_SERVER_IP = details['DB_SERVER_IP']
        DB_SERVICE_NAME = details['DB_SERVICE_NAME']
        DB_PORT = details['DB_PORT']
        DB_USERNAME = details['DB_USERNAME']
        DB_PASSWORD = details['DB_PASSWORD']
        
        try:
            # SQL Sorgusu
            sql = """
                UPDATE app_db 
                SET DB_CON_NAME=%s, DB_TYPE=%s, DB_SERVER_IP=%s, DB_SERVICE_NAME=%s, DB_PORT=%s, DB_USERNAME=%s, DB_PASSWORD=%s 
                WHERE DB_KEY=%s
            """
            cursor.execute(sql, (DB_CON_NAME, DB_TYPE, DB_SERVER_IP, DB_SERVICE_NAME, DB_PORT, DB_USERNAME, DB_PASSWORD, id))
            mysql.connection.commit()
            flash('Connection Updated Successfully!', 'success')
        except Exception as e:
            mysql.connection.rollback()
            flash(f'Error updating connection: {e}', 'error')

        cursor.close()
        return redirect(url_for('connections'))

    # GET işlemi (Mevcut veriyi çekme)
    cursor.execute("SELECT * FROM app_db WHERE DB_KEY = %s", (id,))
    connection = cursor.fetchone()
    cursor.close()
    
    if not connection:
        flash('Connection not found.', 'error')
        return redirect(url_for('connections'))

    return render_template('edit_connection.html', connection=connection)

# --- UYGULAMA BAŞLANGICI ---
if __name__ == '__main__':
    app.run(debug=True)