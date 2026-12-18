from nornir import InitNornir

nr = InitNornir(config_file="config.yaml")


print(nr.inventory.hosts)
print()
print()

print(nr.inventory.hosts['arista3'].data)
print()
print()
print(nr.inventory.hosts['arista3'].items())

