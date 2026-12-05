import qrcode


url = "http://192.168.137.1:8000/?table=4"
img = qrcode.make(url)
img.save("static/qr_table4.png")
print("二维码已生成：static/qr_table3.png，内容是：" + url)