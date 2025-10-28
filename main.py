import qrcode

data =  input('Enter the text or URl: ').strip()
filename = input('Enter the filename: ').strip()

qr = qrcode.QRCode(box_size=10, border =4)  #creates qr code of the provided size parameters
qr.add_data(data)  #adds the data or the URL into the qr code
image = qr.make_image(fill_color= 'black', back_color = "white") #creates the image of the qrcode
image.save(filename)   #saves the name of the image according to the user choice
print(f'QR code saved as {filename}')