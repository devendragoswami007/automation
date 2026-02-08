while(True):
 ip = input("enter ip add : ")
 if ip.startswith("10."):
    print("ip is class A private ip add")
 elif ip.startswith("192.168."):
    print("ip is class C private ip add")
 elif ip.startswith("172.") and float(ip[4:7])>=16.0 and float(ip[4:7])<=31.0:
    print("ip is class B private ip add")
 else:
    print("ip is not private ")
 var = input("do you want to continue:(Y/N)")
 if var.upper() == "Y":
    continue
 else:
    break
print("outside loop")

