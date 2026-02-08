while(True):
    ip = input("Enter an IP address: ")
    x = ip.split(".")
    if x[0].startswith("10"):
        print("class A privte ip add")
    elif x[0].startswith("172") and int(x[1])>=16 and int(x[1])<=31:
        print("class B private ip add")
    elif x[0].startswith("192") and x[1].startswith("168"):
        print("class c private ip add")
    else:
     print("ip is not private ")
    var = input("do you want to continue:(Y/N)")
    if var.upper() == "Y":
     continue
    else:
     break
    print("outside loop")