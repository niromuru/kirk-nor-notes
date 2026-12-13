from nornir import InitNornir
from nornir_netmiko import netmiko_send_command
from nornir.core.filter import F


nr = InitNornir(config_file="config.yaml")
ios_filt = F(groups__contains="ios")
eos_filt = F(groups__contains="eos")

nr = nr.filter(ios_filt|eos_filt)

agg_result = nr.run(task=netmiko_send_command, command_string="show ip arp")

GATEWAY = "10.220.88.1"

for hostname, multi_result in agg_result.items():
    host = multi_result[0].host          # Host object
    groups = [g.name for g in host.groups]
    print(hostname, groups)
    if 'eos' in groups:
        print("EOS")
        for line in multi_result[0].result.splitlines():
            if line.find(GATEWAY) != -1:
            print("The value 10.220.88.1 is in the line.")
            gateway = line.split(' ')[0]
            print(gateway)



r"^\S+\s+(\d{1,3}.\d{1,3}.\d{1,3}.\d{1,3}).*"
