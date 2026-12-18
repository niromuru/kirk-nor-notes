from nornir import InitNornir

nr = InitNornir(config_file="config.yaml")


nr = nr.filter(role='WAN')

print(nr.inventory.hosts)
print()
print()
nr = nr.filter(port=22)

print(nr.inventory.hosts)
'''
print(nr.inventory.hosts['arista1'].data)
print()
print()
print(nr.inventory.hosts['arista1'].items())
'''
