from nornir import InitNornir
from nornir_netmiko import netmiko_send_command
from nornir.core.filter import F

nr = InitNornir(config_file="config.yaml")
filt = F(groups__contains="ios")
nr = nr.filter(filt)

results = nr.run(task=netmiko_send_command, command_string="show run | in hostname")

print(f"Printing the type of the results object: {type(results)}")
print("-" * 50)
print(f"Printing the keys of the results object: {results.keys()}")
print("-" * 50)
print(f"Printing the items of the results object: {results.items()}")
print("-" * 50)
print(f"Printing the values of the results object: {results.values()}")
print("-" * 50)
print()
for k, v in results.items():
    print("-" * 50)
    print(k)
    print(v[0].result)
    print("-" * 50)
print()
