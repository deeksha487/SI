import sys
if len(sys.argv) ==4:
    p =float(sys.argv[1])
    r =float(sys.argv[2])   
    t =float(sys.argv[3])   
    print("user input provided")
else:
    p =1000
    r =5
    t =3
    print("default input used")
si = (p * r * t) / 100
print("The Principal is:", p)
print("The Rate of Interest is:", r)
print("The Time Period is:", t)
print("The Simple Interest is:", si)