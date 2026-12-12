from nornir import InitNornir
nr = InitNornir(config_file="config.yaml")
from nornir.core.filter import F
filt = F(groups__contains="ios")
nr = nr.filter(filt)
print(nr.inventory.hosts)
