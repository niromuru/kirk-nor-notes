from nornir import InitNornir
from nornir_netmiko import netmiko_send_command
import os
#from nornir.core.filter import F
from nornir_utils.plugins.functions import print_result
import random
from netmiko import NetmikoAuthenticationException
from nornir.core.exceptions import NornirSubTaskError


BAD_PASSWORD = "wrong_password"

# Environment variable for automated testing purposes
#if os.environ.get("NORNIR_PASSWORD", False):
#   PASSWORD = os.environ["NORNIR_PASSWORD"]
#else:
#   PASSWORD = getpass()

def uptime(task):


    # Dynamically set the session_log to be unique per host
#   filename = f"{task.host}-output.txt"
#   group_object = task.host.groups[0]
#   group_object.connection_options["netmiko"].extras["session_log"] = filename

    cmd_mapper = {
        "ios": "show clock",
        "eos": "show clock",
        "nxos": "show clock",
        "junos": "show system uptime",
    }
    
    host = task.host
    print()
    print(host)
    print("-" * 50)
    platform = host.platform
    cmd = cmd_mapper[platform]
    #import pdbr; pdbr.set_trace()
    try:
        multi_result = task.run(task=netmiko_send_command, command_string=cmd)
        print(multi_result.result)
    except NornirSubTaskError as e:
        if isinstance(e.result.exception, NetMikoAuthenticationException):
            print(task.results.result)
            # Remove the failed task (so ultimately the Nornir print output is cleaner)
            task.results.pop()

            # For failed devices reset the password to the correct value using environment var
            task.host.password = os.environ["NORNIR_PASSWORD"]
            # Try again (with the correct password)
            multi_result = task.run(task=netmiko_send_command, command_string=cmd)
            print(multi_result.result)
        else:
            return f"Unhandled exception: {e}"

### the following approch doesn't work
#   if  "NetMikoAuthenticationException" in task.results.result:
#       #import pdbr; pdbr.set_trace()
#       #raise ValueError("Bad things happening!")
#       print(f"Authentication error on {task.host}\n")
#       print(task.results.result)
#       task.results.pop()

#       host.password = GOOD_PASSWORD
#       multi_result = task.run(task=netmiko_send_command, command_string=cmd)
#       print_result(multi_result)


def main():
    nr = InitNornir(config_file="config.yaml")
    #import pdbr; pdbr.set_trace()
    for host, data in nr.inventory.hosts.items():
        #data.password = BAD_PASSWORD
        if random.choice([True, False]):
            data.password = BAD_PASSWORD


    #nr = nr.filter(F(groups__contains="nxos"))
    agg_result = nr.run(task=uptime)
#   for hostname, multi_result in agg_result.items():
#       print()
#       print("-" * 40)
#       print(f"{hostname}:") 
#       print(multi_result[1].result)
#       print("-" * 40)
#       print()


if __name__ == "__main__":
    main()

