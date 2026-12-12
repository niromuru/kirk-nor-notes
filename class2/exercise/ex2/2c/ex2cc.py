from nornir import InitNornir
from nornir_netmiko import netmiko_send_command
from nornir.core.filter import F

nr = InitNornir(config_file="config.yaml")
filt = F(groups__contains="ios")
ios_dev= nr.filter(filt)

agg_result = ios_dev.run(task=netmiko_send_command, command_string="show run | i hostname")
#import ipdb; ipdb.set_trace()
host_results = agg_result["cisco3"]
#import ipdb; ipdb.set_trace()

print("Printing host_results[0]")
print("-" * 50)
print(host_results[0])
print("-" * 50)
print("Printing repr(host_results[0]")
print("-" * 50)
print(repr(host_results[0]))
print("-" * 50)
print("Printing host_results.__iter__")
print("-" * 50)
print(host_results.__iter__)
print("-" * 50)

print("Iterating over host_results")
print("-" * 50)
for i in host_results:
    print(i)
