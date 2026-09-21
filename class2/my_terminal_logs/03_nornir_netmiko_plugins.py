
(py3_venv) [niroshen@norn19a results]$
(py3_venv) [niroshen@norn19a results]$
(py3_venv) [niroshen@norn19a results]$ ls
hosts.yaml  ipdb.txt  nornir.log  results_example.py
(py3_venv) [niroshen@norn19a results]$ cd ../nornir_netmiko_plugins/
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$ ls
groups.yaml  hosts.yaml  netmiko_show_ip.py  netmiko_show_ip_2.py  nornir.yaml
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$ cat groups.yaml
---
cisco:
  platform: cisco_ios
  username: pyclass
  password: bogus
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$ cat hosts.yaml
---
cisco3:
  hostname: cisco3.lasthop.io
  groups:
    - cisco

cisco4:
  hostname: cisco4.lasthop.io
  groups:
    - cisco
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$ cat netmiko_show_ip.py
import os
from nornir import InitNornir
from nornir_netmiko import netmiko_send_command

nr = InitNornir(config_file="nornir.yaml")

# Code so automated tests will run properly
nr.inventory.groups["cisco"].password = os.environ["NORNIR_PASSWORD"]

results = nr.run(task=netmiko_send_command, command_string="show ip int brief")
print()
for k, v in results.items():
    print("-" * 50)
    print(k)
    print(v[0].result)
    print("-" * 50)
print()
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$ cat netmiko_show_ip_2.py
import os
from nornir import InitNornir
from nornir_netmiko import netmiko_send_command
from nornir_utils.plugins.functions import print_result

nr = InitNornir(config_file="nornir.yaml")

# Code so automated tests will run properly
nr.inventory.groups["cisco"].password = os.environ["NORNIR_PASSWORD"]

results = nr.run(task=netmiko_send_command, command_string="show ip int brief")
print_result(results)
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$ ls
groups.yaml  hosts.yaml  netmiko_show_ip.py  netmiko_show_ip_2.py  nornir.yaml
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$ cat nornir.yaml
---
inventory:
  plugin: SimpleInventory

runner:
  plugin: threaded
  options:
    num_workers: 10

logging:
  log_file: nornir.out
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$ pip list | grep netmiko
netmiko                      4.7.0
nornir-netmiko               1.0.1
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$ pip list | grep napalm
napalm                       5.2.0
nornir_napalm                0.6.0
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$ ls
groups.yaml  hosts.yaml  netmiko_show_ip.py  netmiko_show_ip_2.py  nornir.yaml
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$ nano netmiko_show_ip.py
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$ cat groups.yaml
---
cisco:
  platform: cisco_ios
  username: pyclass
  password: bogus
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$ printenv | grep NORNIR
NORNIR_PASSWORD=88newclass
NORNIR_INVENTORY_PLUGIN=SimpleInventory
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$ python netmiko_show_ip.py

--------------------------------------------------
cisco3
Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0/0   10.220.88.22    YES NVRAM  up                    up
GigabitEthernet0/0/1   unassigned      YES NVRAM  administratively down down
GigabitEthernet0/1/0   unassigned      YES unset  down                  down
GigabitEthernet0/1/1   unassigned      YES unset  down                  down
GigabitEthernet0/1/2   unassigned      YES unset  down                  down
GigabitEthernet0/1/3   unassigned      YES unset  down                  down
Vlan1                  unassigned      YES unset  up                    down
--------------------------------------------------
--------------------------------------------------
cisco4
Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0/0   10.220.88.23    YES NVRAM  up                    up
GigabitEthernet0/0/1   unassigned      YES unset  administratively down down
GigabitEthernet0/1/0   unassigned      YES unset  down                  down
GigabitEthernet0/1/1   unassigned      YES unset  down                  down
GigabitEthernet0/1/2   unassigned      YES unset  down                  down
GigabitEthernet0/1/3   unassigned      YES unset  down                  down
Vlan1                  unassigned      YES unset  up                    down
--------------------------------------------------

(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$ ### observation : The python code uses the env password and sets it to the groups.yaml password value during execution. 
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$ ssh pyclass@cisco3
ssh: Could not resolve hostname cisco3: Name or service not known
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$ cat hosts.yaml
---
cisco3:
  hostname: cisco3.lasthop.io
  groups:
    - cisco

cisco4:
  hostname: cisco4.lasthop.io
  groups:
    - cisco
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$ ssh pyclass@cisco3.lasthop.io
The authenticity of host 'cisco3.lasthop.io (184.105.247.89)' can't be established.
RSA key fingerprint is SHA256:AmWF97jb9KNkcB+ni52mrlQwPISpd0gEOhvSWXnj4GU.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added 'cisco3.lasthop.io' (RSA) to the list of known hosts.
(pyclass@cisco3.lasthop.io) Password:
(pyclass@cisco3.lasthop.io) Password:



cisco3#exit
Connection to cisco3.lasthop.io closed.
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$ cat netmiko_show_ip.py
import os
from nornir import InitNornir
from nornir_netmiko import netmiko_send_command

nr = InitNornir(config_file="nornir.yaml")

# Code so automated tests will run properly
nr.inventory.groups["cisco"].password = os.environ["NORNIR_PASSWORD"]

results = nr.run(task=netmiko_send_command, command_string="show ip int brief")
print()
for k, v in results.items():
    print("-" * 50)
    print(k)
    print(v[0].result)
    print("-" * 50)
print()
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$ cat netmiko_show_ip_2.py
import os
from nornir import InitNornir
from nornir_netmiko import netmiko_send_command
from nornir_utils.plugins.functions import print_result

nr = InitNornir(config_file="nornir.yaml")

# Code so automated tests will run properly
nr.inventory.groups["cisco"].password = os.environ["NORNIR_PASSWORD"]

results = nr.run(task=netmiko_send_command, command_string="show ip int brief")
print_result(results)
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$ pip list | inc nornir
-bash: inc: command not found
ERROR: Pipe to stdout was broken
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$ pip list | grep nornir
nornir                       3.6.0
nornir-ansible               2023.12.28
nornir_jinja2                1.0.0
nornir_napalm                0.6.0
nornir-netbox                0.3.0
nornir-netmiko               1.0.1
nornir-utils                 0.3.0
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$ python netmiko_show_ip_2.py
netmiko_send_command************************************************************
* cisco3 ** changed : False ****************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0/0   10.220.88.22    YES NVRAM  up                    up
GigabitEthernet0/0/1   unassigned      YES NVRAM  administratively down down
GigabitEthernet0/1/0   unassigned      YES unset  down                  down
GigabitEthernet0/1/1   unassigned      YES unset  down                  down
GigabitEthernet0/1/2   unassigned      YES unset  down                  down
GigabitEthernet0/1/3   unassigned      YES unset  down                  down
Vlan1                  unassigned      YES unset  up                    down
^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* cisco4 ** changed : False ****************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0/0   10.220.88.23    YES NVRAM  up                    up
GigabitEthernet0/0/1   unassigned      YES unset  administratively down down
GigabitEthernet0/1/0   unassigned      YES unset  down                  down
GigabitEthernet0/1/1   unassigned      YES unset  down                  down
GigabitEthernet0/1/2   unassigned      YES unset  down                  down
GigabitEthernet0/1/3   unassigned      YES unset  down                  down
Vlan1                  unassigned      YES unset  up                    down
^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$
