from flask import Flask, render_template, request, redirect, session, url_for
from pymongo import MongoClient
from bson.objectid import ObjectId
import os

app = Flask(__name__)

# --- GÜVENLİK AYARI ---
# Session (oturum) yönetimi için gizli bir anahtar şarttır.
app.secret_key = 'hic_kimse_bilmesin_bu_keyi_123'

# --- MONGODB BAĞLANTISI ---
client = MongoClient('mongodb://localhost:27017/')
db = client['MongoOrnekUygulamaDB']
collection = db['personel_listesi']

# --- SABİT KULLANICI VERİSİ (Şimdilik) ---
USER_DATA = {
    "admin": "123456"
}

# --- GİRİŞ (LOGIN) ROTASI ---
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if username in USER_DATA and USER_DATA[username] == password:
            session['logged_in'] = True
            return redirect(url_for('home'))
        return "Hatalı kullanıcı adı veya şifre! Lütfen geri gidip tekrar deneyin."
    
    return render_template('login.html')

# --- ÇIKIŞ (LOGOUT) ROTASI ---
@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    return redirect(url_for('login'))

# --- ANA SAYFA (LİSTELEME) ---
@app.route('/')
def home():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    
    veriler = list(collection.find())
    return render_template('index.html', veriler=veriler)

# --- VERİ EKLEME ---
@app.route('/ekle', methods=['POST'])
def veri_ekle():
    if not session.get('logged_in'):
        return redirect(url_for('login'))

    ad = request.form.get('personel_ad')
    pozisyon = request.form.get('pozisyon')

    if ad and pozisyon:
        collection.insert_one({'ad': ad, 'pozisyon': pozisyon})
    return redirect(url_for('home'))

# --- VERİ SİLME ---
@app.route('/sil/<id>')
def veri_sil(id):
    if not session.get('logged_in'):
        return redirect(url_for('login'))

    collection.delete_one({'_id': ObjectId(id)})
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
