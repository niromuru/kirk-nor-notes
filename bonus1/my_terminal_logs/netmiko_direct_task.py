
(py3_venv) [niroshen@norn19a netmiko_direct_task]$ ls
config.yaml  netmiko_direct.py
(py3_venv) [niroshen@norn19a netmiko_direct_task]$ cat config.yaml
logging:
  enabled: False

inventory:
  plugin: SimpleInventory
  options:
    host_file: "~/nornir_inventory/hosts.yaml"
    group_file: "~/nornir_inventory/groups.yaml"
    defaults_file: "~/nornir_inventory/defaults.yaml"

runner:
  plugin: serial
(py3_venv) [niroshen@norn19a netmiko_direct_task]$ cat netmiko_direct.py
import pdbr  # noqa
from nornir import InitNornir
from nornir.core.filter import F
from nornir_utils.plugins.functions import print_result  # noqa


def netmiko_direct(task):

    # Manually create Netmiko connection
    net_connect = task.host.get_connection("netmiko", task.nornir.config)
    print()
    print("#" * 80)
    print(net_connect.find_prompt())
    output = net_connect.send_command("show ip int brief")
    print(output)
    print("#" * 80)
    print()


if __name__ == "__main__":
    # Use a context-manager so connections are gracefully closed
    with InitNornir(config_file="config.yaml") as nr:
        ios_filt = F(groups__contains="ios")
        nr_ios = nr.filter(ios_filt)
        nr_ios.run(task=netmiko_direct)
(py3_venv) [niroshen@norn19a netmiko_direct_task]$
(py3_venv) [niroshen@norn19a netmiko_direct_task]$
(py3_venv) [niroshen@norn19a netmiko_direct_task]$ python netmiko_direct.py

################################################################################
cisco3#
Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0/0   10.220.88.22    YES NVRAM  up                    up
GigabitEthernet0/0/1   unassigned      YES NVRAM  administratively down down
GigabitEthernet0/1/0   unassigned      YES unset  down                  down
GigabitEthernet0/1/1   unassigned      YES unset  down                  down
GigabitEthernet0/1/2   unassigned      YES unset  down                  down
GigabitEthernet0/1/3   unassigned      YES unset  down                  down
Vlan1                  unassigned      YES unset  up                    down
################################################################################


################################################################################
cisco4#
Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0/0   10.220.88.23    YES NVRAM  up                    up
GigabitEthernet0/0/1   unassigned      YES unset  administratively down down
GigabitEthernet0/1/0   unassigned      YES unset  down                  down
GigabitEthernet0/1/1   unassigned      YES unset  down                  down
GigabitEthernet0/1/2   unassigned      YES unset  down                  down
GigabitEthernet0/1/3   unassigned      YES unset  down                  down
Vlan1                  unassigned      YES unset  up                    down
################################################################################

(py3_venv) [niroshen@norn19a netmiko_direct_task]$ vi netmiko_direct.py
(py3_venv) [niroshen@norn19a netmiko_direct_task]$ cat netmiko_direct.py
import pdbr  # noqa
from nornir import InitNornir
from nornir.core.filter import F
from nornir_utils.plugins.functions import print_result  # noqa


def netmiko_direct(task):

    # Manually create Netmiko connection
    net_connect = task.host.get_connection("netmiko", task.nornir.config)
    print()
    print("#" * 80)
    print(net_connect.find_prompt())
    output = net_connect.send_command("show ip int brief", textfsm=True)
    print(output)
    print("#" * 80)
    print()


if __name__ == "__main__":
    # Use a context-manager so connections are gracefully closed
    with InitNornir(config_file="config.yaml") as nr:
        ios_filt = F(groups__contains="ios")
        nr_ios = nr.filter(ios_filt)
        nr_ios.run(task=netmiko_direct)
(py3_venv) [niroshen@norn19a netmiko_direct_task]$
(py3_venv) [niroshen@norn19a netmiko_direct_task]$
(py3_venv) [niroshen@norn19a netmiko_direct_task]$ python netmiko_direct.py

################################################################################
cisco3#

################################################################################
cisco4#
(py3_venv) [niroshen@norn19a netmiko_direct_task]$ vi netmiko_direct.py
(py3_venv) [niroshen@norn19a netmiko_direct_task]$
(py3_venv) [niroshen@norn19a netmiko_direct_task]$
(py3_venv) [niroshen@norn19a netmiko_direct_task]$ python netmiko_direct.py

################################################################################
cisco3#
Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0/0   10.220.88.22    YES NVRAM  up                    up
GigabitEthernet0/0/1   unassigned      YES NVRAM  administratively down down
GigabitEthernet0/1/0   unassigned      YES unset  down                  down
GigabitEthernet0/1/1   unassigned      YES unset  down                  down
GigabitEthernet0/1/2   unassigned      YES unset  down                  down
GigabitEthernet0/1/3   unassigned      YES unset  down                  down
Vlan1                  unassigned      YES unset  up                    down
################################################################################


################################################################################
cisco4#
Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0/0   10.220.88.23    YES NVRAM  up                    up
GigabitEthernet0/0/1   unassigned      YES unset  administratively down down
GigabitEthernet0/1/0   unassigned      YES unset  down                  down
GigabitEthernet0/1/1   unassigned      YES unset  down                  down
GigabitEthernet0/1/2   unassigned      YES unset  down                  down
GigabitEthernet0/1/3   unassigned      YES unset  down                  down
Vlan1                  unassigned      YES unset  up                    down
################################################################################

(py3_venv) [niroshen@norn19a netmiko_direct_task]$
(py3_venv) [niroshen@norn19a netmiko_direct_task]$
(py3_venv) [niroshen@norn19a netmiko_direct_task]$ vi netmiko_direct.py
(py3_venv) [niroshen@norn19a netmiko_direct_task]$
(py3_venv) [niroshen@norn19a netmiko_direct_task]$
(py3_venv) [niroshen@norn19a netmiko_direct_task]$ cat netmiko_direct.py
import pdbr  # noqa
from nornir import InitNornir
from nornir.core.filter import F
from nornir_utils.plugins.functions import print_result  # noqa


def netmiko_direct(task):

    # Manually create Netmiko connection
    net_connect = task.host.get_connection("netmiko", task.nornir.config)
    print()
    print("#" * 80)
    print(net_connect.find_prompt())
    output = net_connect.send_command("show ip int brief", use_textfsm=True)
    print(output)
    print("#" * 80)
    print()


if __name__ == "__main__":
    # Use a context-manager so connections are gracefully closed
    with InitNornir(config_file="config.yaml") as nr:
        ios_filt = F(groups__contains="ios")
        nr_ios = nr.filter(ios_filt)
        nr_ios.run(task=netmiko_direct)
(py3_venv) [niroshen@norn19a netmiko_direct_task]$
(py3_venv) [niroshen@norn19a netmiko_direct_task]$
(py3_venv) [niroshen@norn19a netmiko_direct_task]$
(py3_venv) [niroshen@norn19a netmiko_direct_task]$ python netmiko_direct.py

################################################################################
cisco3#
[{'interface': 'GigabitEthernet0/0/0', 'ip_address': '10.220.88.22', 'status': 'up', 'proto': 'up'}, {'interface': 'GigabitEthernet0/0/1', 'ip_address': 'unassigned', 'status': 'administratively down', 'proto': 'down'}, {'interface': 'GigabitEthernet0/1/0', 'ip_address': 'unassigned', 'status': 'down', 'proto': 'down'}, {'interface': 'GigabitEthernet0/1/1', 'ip_address': 'unassigned', 'status': 'down', 'proto': 'down'}, {'interface': 'GigabitEthernet0/1/2', 'ip_address': 'unassigned', 'status': 'down', 'proto': 'down'}, {'interface': 'GigabitEthernet0/1/3', 'ip_address': 'unassigned', 'status': 'down', 'proto': 'down'}, {'interface': 'Vlan1', 'ip_address': 'unassigned', 'status': 'up', 'proto': 'down'}]
################################################################################


################################################################################
cisco4#
[{'interface': 'GigabitEthernet0/0/0', 'ip_address': '10.220.88.23', 'status': 'up', 'proto': 'up'}, {'interface': 'GigabitEthernet0/0/1', 'ip_address': 'unassigned', 'status': 'administratively down', 'proto': 'down'}, {'interface': 'GigabitEthernet0/1/0', 'ip_address': 'unassigned', 'status': 'down', 'proto': 'down'}, {'interface': 'GigabitEthernet0/1/1', 'ip_address': 'unassigned', 'status': 'down', 'proto': 'down'}, {'interface': 'GigabitEthernet0/1/2', 'ip_address': 'unassigned', 'status': 'down', 'proto': 'down'}, {'interface': 'GigabitEthernet0/1/3', 'ip_address': 'unassigned', 'status': 'down', 'proto': 'down'}, {'interface': 'Vlan1', 'ip_address': 'unassigned', 'status': 'up', 'proto': 'down'}]
################################################################################

(py3_venv) [niroshen@norn19a netmiko_direct_task]$
(py3_venv) [niroshen@norn19a netmiko_direct_task]$
(py3_venv) [niroshen@norn19a netmiko_direct_task]$ cat netmiko_direct.py

