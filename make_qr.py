import qrcode

url = "https://matin-mohammadi.ir"

qr = qrcode.QRCode(version=1, box_size=10, border=4)
qr.add_data(url)
qr.make(fit=True)

# نمایش مستقیم در ترمینال (ASCII)
qr.print_ascii(invert=True)

# ذخیره به صورت فایل عکس با رنگ ماتریکسی
img = qr.make_image(fill_color="#00ff41", back_color="#050a07")
img.save("matin-qr.png")
print("✅ فایل matin-qr.png ساخته شد!")
