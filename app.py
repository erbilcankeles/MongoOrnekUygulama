from flask import Flask, render_template, request, redirect
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)

# MongoDB Bağlantısı - bindIp 0.0.0.0 yaptığımız için localhost üzerinden bağlananabilir
client = MongoClient('mongodb://localhost:27017/')
db = client['MongoOrnekUygulamaDB'] # Uygulama adına özel DB
collection = db['personel_listesi']

@app.route('/sil/<id>')
def veri_sil(id):
    # MongoDB'de veriyi silen kod
    collection.delete_one({'_id': ObjectId(id)})
    return redirect('/')


@app.route('/')
def home():
    # MongoDB'deki tüm kayıtları çekiyoruz
    veriler = list(collection.find())
    return render_template('index.html', veriler=veriler)

@app.route('/ekle', methods=['POST'])
def veri_ekle():
    ad = request.form.get('personel_ad')
    pozisyon = request.form.get('pozisyon')
    
    if ad and pozisyon:
        collection.insert_one({'ad': ad, 'pozisyon': pozisyon})
    
    return redirect('/')

if __name__ == '__main__':
    # Uygulamayı dışarıya açıyoruz (Port 5000)
    app.run(host='0.0.0.0', port=5000)
