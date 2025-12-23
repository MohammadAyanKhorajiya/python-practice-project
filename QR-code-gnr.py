import qrcode

# taking upi id as a input from user
upi_id = input("Enter your UPI ID: ")

# upi://pay?pa=UPI_ID&pn=NAME&am=AMOUNT&cu=INR&tn=message

# defining the payment url based on the upi format
# yuou can modify the amount and name as per your requirement

phone_pe_url = f"upi://pay?pa={upi_id}&pn=Recipient&am=1.00&cu=INR&tn=TestPayment "
paytm_url = f"upi://pay?pa={upi_id}&pn=Recipient&am=1.00&cu=INR&tn=TestPayment "
google_pay_url = f"upi://pay?pa={upi_id}&pn=Recipient&am=1.00&cu=INR&tn=TestPayment "

# generating qr code for phone pe
phone_pe_qr = qrcode.make(phone_pe_url)     
paytm_qr = qrcode.make(paytm_url)
google_pay_qr = qrcode.make(google_pay_url)

# saving the qr code as image
phone_pe_qr.save("phone_pe_qr.png")     
paytm_qr.save("paytm_qr.png")
google_pay_qr.save("google_pay_qr.png")

# displaying success message
# display the QR code (you may need to install PIL/PILOOW library for this)
phone_pe_qr.show()     
paytm_qr.show()     
google_pay_qr.show()

