# Flask kütüphanesini içe aktarıyoruz. Bu kütüphane sayesinde web sayfaları oluşturabiliriz.
from flask import Flask, render_template

# Flask uygulamamızı oluşturuyoruz.
app = Flask(__name__)

# Bu fonksiyon, bir evin büyüklüğüne, ışık sayısına ve elektrikli cihaz sayısına göre enerji tüketimini hesaplar.
def result_calculate(size, lights, device):
    # Ev büyüklüğü katsayısı (her metrekare için enerji tüketimi)
    home_coef = 100
    # Işık başına enerji tüketim katsayısı
    light_coef = 0.04
    # Elektrikli cihaz başına enerji tüketim katsayısı
    devices_coef = 5
    # Hesaplama işlemi
    return size * home_coef + lights * light_coef + device * devices_coef 

# İlk sayfamız, kullanıcıyı karşılayan bir ana sayfa.
@app.route('/')
def index():
    # Ana sayfanın HTML dosyasını (index.html) gösteriyoruz.
    return render_template('index.html')

# İkinci sayfa: Kullanıcıdan ev büyüklüğünü aldıktan sonra, kaç ışık kullanıldığını soruyoruz.
@app.route('/<size>')
def lights(size):
    # lights.html sayfasını gösteriyoruz ve ev büyüklüğünü bu sayfaya gönderiyoruz.
    return render_template(
                            'lights.html', 
                            size=size
                           )

# Üçüncü sayfa: Kullanıcıdan kaç elektrikli cihaz kullandığını soruyoruz.
@app.route('/<size>/<lights>')
def electronics(size, lights):
    # electronics.html sayfasını gösteriyoruz ve büyüklük ve ışık bilgilerini bu sayfaya gönderiyoruz.
    return render_template(
                            'electronics.html',
                            size=size, 
                            lights=lights                           
                           )

# Dördüncü ve son sayfa: Kullanıcıya enerji tüketimini gösteriyoruz.
@app.route('/<size>/<lights>/<device>')
def end(size, lights, device):
    # end.html sayfasını gösteriyoruz ve hesaplanan sonucu bu sayfaya gönderiyoruz.
    return render_template('end.html', 
                            result=result_calculate(int(size),
                                                    int(lights), 
                                                    int(device)
                                                    )
                        )

# Uygulamamızı çalıştırıyoruz. Debug modunu açtık ki hataları kolayca görelim.
app.run(debug=True)
