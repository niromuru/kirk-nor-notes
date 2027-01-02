
(py3_venv) [niroshen@norn19a netmiko_prompting]$ cd ..
(py3_venv) [niroshen@norn19a bonus1]$ ls -lrt
total 0
drwxr-xr-x. 2 niroshen niroshen  98 Jan  1 23:17 netmiko_napalm
drwxr-xr-x. 2 niroshen niroshen  74 Jan  1 23:17 netmiko_multiline
drwxr-xr-x. 2 niroshen niroshen  66 Jan  1 23:17 napalm_nxos_ssh
drwxr-xr-x. 2 niroshen niroshen  83 Jan  1 23:17 napalm_direct_task
drwxr-xr-x. 2 niroshen niroshen  68 Jan  1 23:17 netmiko_telnet
drwxr-xr-x. 2 niroshen niroshen  68 Jan  1 23:17 netmiko_ssh_proxy
drwxr-xr-x. 2 niroshen niroshen 110 Jan  1 23:17 netmiko_ssh_keys
drwxr-xr-x. 4 niroshen niroshen  35 Jan  1 23:17 transform_function
drwxr-xr-x. 3 niroshen niroshen 122 Jan  2 01:12 ansible_inventory
drwxr-xr-x. 2 niroshen niroshen  50 Jan  2 02:36 netmiko_direct_task
drwxr-xr-x. 2 niroshen niroshen  53 Jan  2 02:46 netmiko_prompting
drwxr-xr-x. 2 niroshen niroshen 121 Jan  2 02:54 my_terminal_logs
(py3_venv) [niroshen@norn19a bonus1]$
(py3_venv) [niroshen@norn19a bonus1]$
(py3_venv) [niroshen@norn19a bonus1]$
(py3_venv) [niroshen@norn19a bonus1]$ cd netmiko_telnet
(py3_venv) [niroshen@norn19a netmiko_telnet]$ ls
config.yaml  hosts.yaml  netmiko_telnet.py
(py3_venv) [niroshen@norn19a netmiko_telnet]$
(py3_venv) [niroshen@norn19a netmiko_telnet]$
(py3_venv) [niroshen@norn19a netmiko_telnet]$ cat config.yaml
logging:
  enabled: False

inventory:
  plugin: SimpleInventory
  options:
    host_file: "hosts.yaml"
    group_file: "~/nornir_inventory/groups.yaml"
    defaults_file: "~/nornir_inventory/defaults.yaml"
(py3_venv) [niroshen@norn19a netmiko_telnet]$ cat hosts.yaml
---
cisco1:
  hostname: cisco1.lasthop.io
  groups:
      - ios
  connection_options:
    netmiko:
      platform: cisco_ios_telnet
      port: 23
      extras: {}
    napalm:
      extras:
        optional_args: {}

cisco3:
    hostname: cisco3.lasthop.io
    groups:
      - ios

cisco4:
    hostname: cisco4.lasthop.io
    groups:
      - ios

nxos1:
    hostname: nxos1.lasthop.io
    groups:
      - nxos

nxos2:
    hostname: nxos2.lasthop.io
    groups:
      - nxos

arista1:
    hostname: arista1.lasthop.io
    groups:
      - eos

arista2:
    hostname: arista2.lasthop.io
    groups:
      - eos

arista3:
    hostname: arista3.lasthop.io
    groups:
      - eos

arista4:
    hostname: arista4.lasthop.io
    groups:
      - eos

srx2:
    hostname: srx2.lasthop.io
    groups:
      - junos
(py3_venv) [niroshen@norn19a netmiko_telnet]$ ls
config.yaml  hosts.yaml  netmiko_telnet.py
(py3_venv) [niroshen@norn19a netmiko_telnet]$ cat netmiko_telnet.py
from nornir import InitNornir


def netmiko_direct(task):

    # Manually create Netmiko connection
    # import ipdb; ipdb.set_trace()
    net_connect = task.host.get_connection("netmiko", task.nornir.config)
    print(net_connect.find_prompt())
    output = net_connect.send_command("show ip int brief")
    print(output)


if __name__ == "__main__":
    # Use a context-manager so connections are gracefully closed
    with InitNornir(config_file="config.yaml") as nr:
        nr_cisco1 = nr.filter(name="cisco1")
        nr_cisco1.run(task=netmiko_direct)
(py3_venv) [niroshen@norn19a netmiko_telnet]$ cd ..
(py3_venv) [niroshen@norn19a bonus1]$ ls -lrt
total 0
drwxr-xr-x. 2 niroshen niroshen  98 Jan  1 23:17 netmiko_napalm
drwxr-xr-x. 2 niroshen niroshen  74 Jan  1 23:17 netmiko_multiline
drwxr-xr-x. 2 niroshen niroshen  66 Jan  1 23:17 napalm_nxos_ssh
drwxr-xr-x. 2 niroshen niroshen  83 Jan  1 23:17 napalm_direct_task
drwxr-xr-x. 2 niroshen niroshen  68 Jan  1 23:17 netmiko_telnet
drwxr-xr-x. 2 niroshen niroshen  68 Jan  1 23:17 netmiko_ssh_proxy
drwxr-xr-x. 2 niroshen niroshen 110 Jan  1 23:17 netmiko_ssh_keys
drwxr-xr-x. 4 niroshen niroshen  35 Jan  1 23:17 transform_function
drwxr-xr-x. 3 niroshen niroshen 122 Jan  2 01:12 ansible_inventory
drwxr-xr-x. 2 niroshen niroshen  50 Jan  2 02:36 netmiko_direct_task
drwxr-xr-x. 2 niroshen niroshen  53 Jan  2 02:46 netmiko_prompting
drwxr-xr-x. 2 niroshen niroshen 121 Jan  2 02:54 my_terminal_logs
(py3_venv) [niroshen@norn19a bonus1]$
(py3_venv) [niroshen@norn19a bonus1]$
(py3_venv) [niroshen@norn19a bonus1]$
(py3_venv) [niroshen@norn19a bonus1]$ cd netmiko_ssh_keys
(py3_venv) [niroshen@norn19a netmiko_ssh_keys]$ ls
config.yaml  defaults.yaml  groups.yaml  hosts.yaml  netmiko_ssh_keys.py
(py3_venv) [niroshen@norn19a netmiko_ssh_keys]$ cat config.yaml
logging:
  enabled: False

inventory:
  plugin: SimpleInventory
  options:
    host_file: "hosts.yaml"
    group_file: "groups.yaml"
    defaults_file: "defaults.yaml"

runner:
  plugin: serial
(py3_venv) [niroshen@norn19a netmiko_ssh_keys]$
(py3_venv) [niroshen@norn19a netmiko_ssh_keys]$
(py3_venv) [niroshen@norn19a netmiko_ssh_keys]$ ls
config.yaml  defaults.yaml  groups.yaml  hosts.yaml  netmiko_ssh_keys.py
(py3_venv) [niroshen@norn19a netmiko_ssh_keys]$ cat defaults.yaml
---
username: testuser
(py3_venv) [niroshen@norn19a netmiko_ssh_keys]$ cat groups.yaml
---
ios:
  platform: ios
  connection_options:
    netmiko:
      platform: cisco_ios
      username: student1
      extras:
        use_keys: True
        key_file: "~/.ssh/student_key"
        disabled_algorithms: {'pubkeys': ['rsa-sha2-256', 'rsa-sha2-512']}
    napalm:
      extras:
        optional_args: {}

nxos:
  platform: nxos
  connection_options:
    netmiko:
      platform: cisco_nxos
      extras: {}
    napalm:
      port: 8443
      extras:
        optional_args: {}

eos:
  platform: eos
  connection_options:
    netmiko:
      platform: arista_eos
      extras:
        global_delay_factor: 5
    napalm:
      extras:
        optional_args: {}

junos:
  platform: junos
  connection_options:
    netmiko:
      platform: juniper_junos
      extras: {}
    napalm:
      extras:
        optional_args: {}
(py3_venv) [niroshen@norn19a netmiko_ssh_keys]$
(py3_venv) [niroshen@norn19a netmiko_ssh_keys]$
(py3_venv) [niroshen@norn19a netmiko_ssh_keys]$
(py3_venv) [niroshen@norn19a netmiko_ssh_keys]$ ls
config.yaml  defaults.yaml  groups.yaml  hosts.yaml  netmiko_ssh_keys.py
(py3_venv) [niroshen@norn19a netmiko_ssh_keys]$ cat hosts.yaml
---
cisco3:
    hostname: cisco3.lasthop.io
    groups:
      - ios

cisco4:
    hostname: cisco4.lasthop.io
    groups:
      - ios

nxos1:
    hostname: nxos1.lasthop.io
    groups:
      - nxos

nxos2:
    hostname: nxos2.lasthop.io
    groups:
      - nxos

arista1:
    hostname: arista1.lasthop.io
    groups:
      - eos

arista2:
    hostname: arista2.lasthop.io
    groups:
      - eos

arista3:
    hostname: arista3.lasthop.io
    groups:
      - eos

arista4:
    hostname: arista4.lasthop.io
    groups:
      - eos

srx2:
    hostname: srx2.lasthop.io
    groups:
      - junos
(py3_venv) [niroshen@norn19a netmiko_ssh_keys]$
(py3_venv) [niroshen@norn19a netmiko_ssh_keys]$
(py3_venv) [niroshen@norn19a netmiko_ssh_keys]$ ls
config.yaml  defaults.yaml  groups.yaml  hosts.yaml  netmiko_ssh_keys.py
(py3_venv) [niroshen@norn19a netmiko_ssh_keys]$
(py3_venv) [niroshen@norn19a netmiko_ssh_keys]$
(py3_venv) [niroshen@norn19a netmiko_ssh_keys]$
(py3_venv) [niroshen@norn19a netmiko_ssh_keys]$ cat netmiko_ssh_keys.py
from nornir import InitNornir


def netmiko_direct(task):

    # Manually create Netmiko connection
    net_connect = task.host.get_connection("netmiko", task.nornir.config)
    print(net_connect.find_prompt())

    output = net_connect.send_command("show ip int brief")
    print(output)


if __name__ == "__main__":
    # Use a context-manager so connections are gracefully closed
    with InitNornir(config_file="config.yaml") as nr:
        nr_cisco4 = nr.filter(name="cisco4")
        nr_cisco4.run(task=netmiko_direct)
(py3_venv) [niroshen@norn19a netmiko_ssh_keys]$
(py3_venv) [niroshen@norn19a netmiko_ssh_keys]$
(py3_venv) [niroshen@norn19a netmiko_ssh_keys]$ python netmiko_ssh_keys.py
cisco4#
Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0/0   10.220.88.23    YES NVRAM  up                    up
GigabitEthernet0/0/1   unassigned      YES unset  administratively down down
GigabitEthernet0/1/0   unassigned      YES unset  down                  down
GigabitEthernet0/1/1   unassigned      YES unset  down                  down
GigabitEthernet0/1/2   unassigned      YES unset  down                  down
GigabitEthernet0/1/3   unassigned      YES unset  down                  down
Vlan1                  unassigned      YES unset  up                    down
(py3_venv) [niroshen@norn19a netmiko_ssh_keys]$
(py3_venv) [niroshen@norn19a netmiko_ssh_keys]$
(py3_venv) [niroshen@norn19a netmiko_ssh_keys]$
(py3_venv) [niroshen@norn19a netmiko_ssh_keys]$

