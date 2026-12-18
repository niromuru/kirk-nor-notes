from nornir import InitNornir

nr = InitNornir(config_file="config.yaml")


nr = nr.filter(hostname='arista1.lasthop.io')


print(nr.inventory.hosts)
print()
print()

print(nr.inventory.hosts['arista1'].data)
print()
print()
print(nr.inventory.hosts['arista1'].items())

