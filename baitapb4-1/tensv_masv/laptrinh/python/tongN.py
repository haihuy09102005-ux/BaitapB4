a = int(input('nhap so '))
while a <=0 :
    print("nhap lai so ko phai so nguyen duong")
    a = int(input("nhap lai "))

tong = 0 
i = 1 
while i <= a:
    tong += i
    i += 1
print (" tinh tong tu 1 den n la ",tong)

if tong % 2 == 0 :
    print('la so chan')
else: 
    print("la so le")