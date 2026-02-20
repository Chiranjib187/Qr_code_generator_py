import pyqrcode

s = "http://127.0.0.1:5500/index.html"

url = pyqrcode.create(s)

url.svg("Chiranjib.svg", scale = 6)

print("QR generated successfully !!")
