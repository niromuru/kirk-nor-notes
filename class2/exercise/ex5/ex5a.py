from nornir import InitNornir
from nornir_netmiko import netmiko_send_command
from nornir.core.filter import F
from nornir_utils.plugins.functions import print_result


nr = InitNornir(config_file="config.yaml")

ios_filt=F(groups__contains="ios")

nr = nr.filter(ios_filt)

results = nr.run(task=netmiko_send_command, command_string="sh ip int brief")

print_result(results)
