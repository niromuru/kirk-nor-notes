from nornir import InitNornir
from nornir.core.filter import F

nr = InitNornir(config_file="config.yaml")

#sfo = F(groups__contains = "sfo")
agg = F(role="AGG")


WAN_filt = F(role="WAN")
wifi_filt = F(site_details__wifi_password__contains="racecar")
nr = nr.filter(WAN_filt & ~wifi_filt)




print(nr.inventory.hosts)
print()
print()

print()
print()
#print(nr.inventory.hosts['arista3'].items())

