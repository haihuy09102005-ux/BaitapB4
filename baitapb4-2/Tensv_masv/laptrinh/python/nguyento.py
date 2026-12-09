a =  int(input("nhap so"))
if a<2:
    print("la so nguyen to")
else:
    dem = 0 
    for i in range (1, a + 1 ):
        if a % i == 0 :
            dem += 1
    if dem == 2 :
        print("la so nguyen to")
    else:
        print("khon phai so nguyen to")