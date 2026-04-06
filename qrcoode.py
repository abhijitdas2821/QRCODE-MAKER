import qrcode
qr = qrcode.make("https://www.linkedin.com/in/abhijit-das-334200338?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=android_app")
qr.save("my_qrcode.png")
print("qrcode generated successfully")