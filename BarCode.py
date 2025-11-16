import qrcode

# Your data
company = 'BIKS SOFTWARES'
name = 'ISAAC MUUO'
phone_number = '0793610686'
id_number = '41174237'
no_plate = 'KMGT-440F'

# Combine all info into one formatted text
data = f"""
Company: {company}
Name: {name}
Phone: {phone_number}
ID Number: {id_number}
Number Plate: {no_plate}
"""

# Generate QR code
img = qrcode.make(data)

# Save the QR image
img.save('ISAAC.png')

print("QR code generated successfully as ISAAC.png ✅")
