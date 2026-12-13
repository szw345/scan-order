import qrcode


url = "http://8.138.36.91:8000/?table=3"
img = qrcode.make(url)
img.save("static/qr_table4.png")
print("二维码已生成：static/qr_table3.png，内容是：" + url)