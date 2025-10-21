def distancetimesrate(a,b):
    fee = a*b
    return fee
    
distance = int(input("Enter distance in kilometers: "))
rate = int(input("Enter rate per kilometer (₱):"))
fee=distancetimesrate(distance,rate)
print(f'Total Delivery Fee: ₱{fee}')
