from nornir import InitNornir
from nornir_napalm.plugins.tasks import napalm_get
from rich import print
from nornir.core.filter import F
import os
import re
import ipdb

DEFAULT_GATEWAY = os.environ.get("EOS_GATEWAY", "10.220.88.1")


nr = InitNornir(config_file="config.yaml")

ios_filt = F(groups__contains="ios")
eos_filt = F(groups__contains="eos")
nr = nr.filter(ios_filt | eos_filt)
my_results = nr.run(task=napalm_get, getters=["arp_table"])

parsed_results = []

for host, multi_resut in my_results.items():
    output = multi_resut[0].result['arp_table']
    #print(output)
    desired_data = {}
    for d in output:
        if d['ip']==DEFAULT_GATEWAY:
            desired_data = d
            break
    #print(desired_data)
    #print(f"Host: {host}, Gateway: {desired_data})
    parsed_results.append((host, desired_data))

#print(parsed_results)

print()
for host, gw_data in parsed_results:
    print(f"Host: {host}, Gateway: {gw_data}")
print()
