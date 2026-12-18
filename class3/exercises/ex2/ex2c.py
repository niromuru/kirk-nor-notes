from nornir import InitNornir
from nornir.core.filter import F

nr = InitNornir(config_file="config.yaml")

sfo = F(groups__contains = "sfo")

nr = nr.filter(sfo)


print(nr.inventory.hosts)
print()
print()

print(nr.inventory.hosts['arista1'].data)
print()
print()
print(nr.inventory.hosts['arista1'].items())

