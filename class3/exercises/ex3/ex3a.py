from nornir import InitNornir
from nornir.core.filter import F

nr = InitNornir(config_file="config.yaml")

#sfo = F(groups__contains = "sfo")
agg = F(role="AGG")

nr = nr.filter(agg)


print(nr.inventory.hosts)
print()
print()

print()
print()
print(nr.inventory.hosts['arista3'].items())

