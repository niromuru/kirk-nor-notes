from getpass import getpass
import os
from nornir import InitNornir
from nornir.core.filter import F
from nornir_netmiko import netmiko_send_command
from nornir_utils.plugins.functions import print_result


# Environment variable for automated testing purposes
if os.environ.get("NORNIR_PASSWORD", False):
    PASSWORD = os.environ["NORNIR_PASSWORD"]
else:
    PASSWORD = getpass()


def main():
    nr = InitNornir(config_file="config.yaml")
    nr = nr.filter(F(groups__contains="eos"))
    for hostname, host_obj in nr.inventory.hosts.items():
        host_obj.password = PASSWORD
    agg_result = nr.run(task=netmiko_send_command, command_string="show mac address-table")
    print_result(agg_result)

if __name__ == "__main__":
    main()
