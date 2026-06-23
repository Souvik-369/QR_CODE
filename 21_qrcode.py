# import qrcode as qr
# from  PIL import Image
# s=qr.QRCode(version=5,error_correction=qr.ERROR_CORRECT_H,box_size=12,border=4)
# s.add_data('https://www.youtube.com/@Helllosksts2025')
# s.make(fit=True)
# img=s.make_image(fill_color='black', back_color='white')
# img.save('My youtube channel.png')



import qrcode
class QRCodeGenerator:
    def __init__(self):
        self.menu()
    def menu(self):
        user_input=input(''' 1. generate QR code
                         2. exit
                         Enter your choice 1 or 2:''')
        if user_input=='1':
            self.generate()
        else:
            exit()
    def generate(self):
        url='https://www.youtube.com/@Helllosksts2025'
        qr_code=qrcode.QRCode(version=5,error_correction=qrcode.ERROR_CORRECT_H,box_size=12,border=4)

        qr_code.add_data(url)
        qr_code.make(fit=True)

        img=qr_code.make_image (fill_color='black', back_color='white')

        file_name = input("Youtube channel ")

        img.save(file_name + ".png")

        print("QR Code generated successfully!")

        self.menu()


obj = QRCodeGenerator()