from nornir import InitNornir
from nornir.core.filter import F

nr = InitNornir(config_file="config.yaml")

#sfo = F(groups__contains = "sfo")
agg = F(role="AGG")


sea_filt = F(groups__contains="sea")
sfo_filt = F(groups__contains="sfo")
nr = nr.filter(sea_filt | sfo_filt)




print(nr.inventory.hosts)
print()
print()

print()
print()
#print(nr.inventory.hosts['arista3'].items())

