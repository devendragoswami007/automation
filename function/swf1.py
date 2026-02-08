# vlans = [10,20,30,40]
# switches = ["sw1","sw2","sw3"]
# sites = ["DL","HYD","MUM"]

# def config_vlan(vlans,switches,sites):
#     for site in sites:
#         print(f"configuring {site}")
#         for switch in switches:
#             print(f"configring {switch}")
#             for vlan in vlans:
#              print (f"configring {vlan}")


# config = config_vlan(vlans,switches,sites)

vlans = [100, 20, 300, 40]
switches = ["sw-A", "sw2", "swX"]
sites = ["Site-Delhi", "Site-Mumbai", "Site-Patna"]


def config_vlan(sites, switches, vlans):
    for site in sites:
        print(f"Configuring {site}")
        for sw in switches:
            print(f"Configuring {sw}")
            for vlan in vlans:
                print(f"vlan {vlan}")
                print(f" name vlan_{vlan}")
       

config_vlan(sites, switches, vlans)