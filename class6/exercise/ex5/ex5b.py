from nornir import InitNornir
from nornir.core.exceptions import NornirSubTaskError
from nornir_netmiko import netmiko_send_command
from nornir_utils.plugins.functions import print_result
from netmiko.exceptions import NetmikoAuthenticationException
import os
import random

BAD_PASSWORD = "wrong_password"


def uptime(task):
    cmd_mapper = {
        "ios": "show clock",
        "eos": "show clock",
        "nxos": "show clock",
        "junos": "show system uptime",
    }
    cmd = cmd_mapper[task.host.platform]

    try:
        task.run(task=netmiko_send_command, command_string=cmd)
    except NornirSubTaskError as e:
        if not isinstance(e.result.exception, NetmikoAuthenticationException):
            raise  # keep the host marked as failed
        print()
        print(task.host)
        print("-" * 50)
        print(f"{task.host}: authentication failed\n{e.result.exception}")

        # Remove the failed subtask result
        task.results.pop()

        # Retry with the correct password
        task.host.password = os.environ["NORNIR_PASSWORD"]
        task.run(task=netmiko_send_command, command_string=cmd)

def main():
    nr = InitNornir(config_file="config.yaml")
    for data in nr.inventory.hosts.values():
        if random.choice([True, False]):
            data.password = BAD_PASSWORD

    agg_result = nr.run(task=uptime)
    print_result(agg_result)  # shows output AND any hidden exceptions

if __name__ == "__main__":
    main()
