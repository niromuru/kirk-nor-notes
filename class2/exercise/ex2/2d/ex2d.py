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

task_result = host_results[0]

print("Printing type of task_result")
print("-" * 50)
print(type(task_result))
print("-" * 50)
print("printing task_result.host")
print("-" * 50)
print(task_result.host)
print("-" * 50)
print("printing task_result.name")
print("-" * 50)
print(task_result.name)
print("-" * 50)
print("printing task_result.result")
print("-" * 50)
print(task_result.result)
print("-" * 50)
print("printing task_result.failed")
print("-" * 50)
print(task_result.failed)
print("-" * 50)


