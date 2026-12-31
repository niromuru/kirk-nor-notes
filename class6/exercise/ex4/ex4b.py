from nornir import InitNornir
from nornir_netmiko import netmiko_send_command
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

def uptime(task):

    # pdbr.set_trace()

    # Dynamically set the session_log to be unique per host
    filename = f"{task.host}-output.txt"
    group_object = task.host.groups[0]
    group_object.connection_options["netmiko"].extras["session_log"] = filename

    cmd_mapper = {
        "ios": "show version | inc uptime",
        "eos": "show version | inc Uptime",
        "nxos": "show version | inc uptime",
        "junos": "show system uptime | match System",
    }
    host = task.host
    platform = host.platform
    cmd = cmd_mapper[platform]
    multi_result = task.run(task=netmiko_send_command, command_string=cmd)
    print(multi_result)


def main():
    nr = InitNornir(config_file="config.yaml")
    nr = nr.filter(F(groups__contains="nxos"))
    agg_result = nr.run(task=uptime)
    for hostname, multi_result in agg_result.items():
        print()
        print("-" * 40)
        print(f"{hostname}: {multi_result[1].result}")
        print("-" * 40)
        print()


if __name__ == "__main__":
    main()

