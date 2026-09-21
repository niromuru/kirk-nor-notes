
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$
(py3_venv) [niroshen@norn19a nornir_netmiko_plugins]$ cd ../nornir_napalm_plugins/
(py3_venv) [niroshen@norn19a nornir_napalm_plugins]$ ls
enable  napalm_bgp  napalm_example
(py3_venv) [niroshen@norn19a nornir_napalm_plugins]$ cat enable/
cat: enable/: Is a directory
(py3_venv) [niroshen@norn19a nornir_napalm_plugins]$ tree
.
├── enable
│   ├── groups.yaml
│   ├── hosts.yaml
│   ├── napalm_config.py
│   └── nornir.yaml
├── napalm_bgp
│   ├── groups.yaml
│   ├── hosts.yaml
│   ├── napalm_bgp.py
│   └── nornir.yaml
└── napalm_example
    ├── groups.yaml
    ├── hosts.yaml
    ├── napalm_arp.py
    ├── napalm_facts.py
    ├── napalm_lldp.py
    └── nornir.yaml

3 directories, 14 files
(py3_venv) [niroshen@norn19a nornir_napalm_plugins]$ cd napalm_example/
(py3_venv) [niroshen@norn19a napalm_example]$ ls
groups.yaml  hosts.yaml  napalm_arp.py  napalm_facts.py  napalm_lldp.py  nornir.yaml
(py3_venv) [niroshen@norn19a napalm_example]$ cat groups.yaml
---
cisco:
  platform: ios
  username: pyclass
  password: bogus
(py3_venv) [niroshen@norn19a napalm_example]$ cat hosts.yaml
---
cisco3:
  hostname: cisco3.lasthop.io
  groups:
    - cisco

cisco4:
  hostname: cisco4.lasthop.io
  groups:
    - cisco
(py3_venv) [niroshen@norn19a napalm_example]$ cat nornir.yaml
---
inventory:
  plugin: SimpleInventory
runner:
  plugin: threaded
  options:
    num_workers: 10
logging:
  log_file: nornir.out
(py3_venv) [niroshen@norn19a napalm_example]$ cat napalm_facts.py
import os
from rich import print
from nornir import InitNornir
from nornir_napalm.plugins.tasks import napalm_get

nr = InitNornir(config_file="nornir.yaml")

# Code so automated tests will run properly
nr.inventory.groups["cisco"].password = os.environ["NORNIR_PASSWORD"]

results = nr.run(task=napalm_get, getters=["facts"])
print()
for k, v in results.items():
    print("-" * 50)
    print(k)
    print(v[0].result)
    print("-" * 50)
print()
(py3_venv) [niroshen@norn19a napalm_example]$ python napalm_facts.py

--------------------------------------------------
cisco3
{
    'facts': {
        'uptime': 9970620.0,
        'vendor': 'Cisco',
        'os_version': 'ISR Software (ARMV8EL_LINUX_IOSD-UNIVERSALK9_IAS-M), Version 16.12.3, RELEASE SOFTWARE (fc5)',
        'serial_number': 'FGL222290LB',
        'model': 'C1111-4P',
        'hostname': 'cisco3',
        'fqdn': 'cisco3.not set',
        'interface_list': [
            'GigabitEthernet0/0/0',
            'GigabitEthernet0/0/1',
            'GigabitEthernet0/1/0',
            'GigabitEthernet0/1/1',
            'GigabitEthernet0/1/2',
            'GigabitEthernet0/1/3',
            'Vlan1'
        ]
    }
}
--------------------------------------------------
--------------------------------------------------
cisco4
{
    'facts': {
        'uptime': 71580420.0,
        'vendor': 'Cisco',
        'os_version': 'ISR Software (ARMV8EL_LINUX_IOSD-UNIVERSALK9_IAS-M), Version 16.12.3, RELEASE SOFTWARE (fc5)',
        'serial_number': 'FGL223392W1',
        'model': 'C1111-4P',
        'hostname': 'cisco4',
        'fqdn': 'cisco4.not set',
        'interface_list': [
            'GigabitEthernet0/0/0',
            'GigabitEthernet0/0/1',
            'GigabitEthernet0/1/0',
            'GigabitEthernet0/1/1',
            'GigabitEthernet0/1/2',
            'GigabitEthernet0/1/3',
            'Vlan1'
        ]
    }
}
--------------------------------------------------

(py3_venv) [niroshen@norn19a napalm_example]$
(py3_venv) [niroshen@norn19a napalm_example]$
(py3_venv) [niroshen@norn19a napalm_example]$ cat napalm_lldp.py
import os
from rich import print
from nornir import InitNornir
from nornir_napalm.plugins.tasks import napalm_get

nr = InitNornir(config_file="nornir.yaml")

# Code so automated tests will run properly
nr.inventory.groups["cisco"].password = os.environ["NORNIR_PASSWORD"]

results = nr.run(task=napalm_get, getters=["lldp_neighbors"])
print()
for k, v in results.items():
    print("-" * 50)
    print(k)
    print(v[0].result)
    print("-" * 50)
print()
(py3_venv) [niroshen@norn19a napalm_example]$ python napalm_lldp.py

--------------------------------------------------
cisco3
{'lldp_neighbors': {'GigabitEthernet0/0/0': [{'port': '16', 'hostname': 'twb-sf-hpsw1'}]}}
--------------------------------------------------
--------------------------------------------------
cisco4
{'lldp_neighbors': {'GigabitEthernet0/0/0': [{'port': '17', 'hostname': 'twb-sf-hpsw1'}]}}
--------------------------------------------------

(py3_venv) [niroshen@norn19a napalm_example]$ cat napalm_arp.py
import os
from nornir import InitNornir
from nornir_napalm.plugins.tasks import napalm_get
from rich import print

nr = InitNornir(config_file="nornir.yaml")

# Code so automated tests will run properly
nr.inventory.groups["cisco"].password = os.environ["NORNIR_PASSWORD"]

results = nr.run(task=napalm_get, getters=["facts", "arp_table"])
print()
for k, v in results.items():
    print("-" * 50)
    print(k)
    print(v[0].result)
    print("-" * 50)
print()
(py3_venv) [niroshen@norn19a napalm_example]$
(py3_venv) [niroshen@norn19a napalm_example]$
(py3_venv) [niroshen@norn19a napalm_example]$ python napalm_arp.py

--------------------------------------------------
cisco3
{
    'facts': {
        'uptime': 9970800.0,
        'vendor': 'Cisco',
        'os_version': 'ISR Software (ARMV8EL_LINUX_IOSD-UNIVERSALK9_IAS-M), Version 16.12.3, RELEASE SOFTWARE (fc5)',
        'serial_number': 'FGL222290LB',
        'model': 'C1111-4P',
        'hostname': 'cisco3',
        'fqdn': 'cisco3.not set',
        'interface_list': [
            'GigabitEthernet0/0/0',
            'GigabitEthernet0/0/1',
            'GigabitEthernet0/1/0',
            'GigabitEthernet0/1/1',
            'GigabitEthernet0/1/2',
            'GigabitEthernet0/1/3',
            'Vlan1'
        ]
    },
    'arp_table': [
        {'interface': 'GigabitEthernet0/0/0', 'mac': '00:24:C4:E9:48:AE', 'ip': '10.220.88.1', 'age': 7.0},
        {'interface': 'GigabitEthernet0/0/0', 'mac': 'C8:9C:1D:EA:0E:B6', 'ip': '10.220.88.20', 'age': 14.0},
        {'interface': 'GigabitEthernet0/0/0', 'mac': 'A0:93:51:41:B7:80', 'ip': '10.220.88.22', 'age': -1.0},
        {'interface': 'GigabitEthernet0/0/0', 'mac': '50:2F:A8:B1:69:00', 'ip': '10.220.88.23', 'age': 83.0},
        {'interface': 'GigabitEthernet0/0/0', 'mac': '00:AA:FC:05:B5:13', 'ip': '10.220.88.28', 'age': 156.0},
        {'interface': 'GigabitEthernet0/0/0', 'mac': '00:AC:FC:59:97:F2', 'ip': '10.220.88.31', 'age': 167.0},
        {'interface': 'GigabitEthernet0/0/0', 'mac': '00:01:00:FF:00:01', 'ip': '10.220.88.37', 'age': 92.0},
        {'interface': 'GigabitEthernet0/0/0', 'mac': '00:02:00:FF:00:01', 'ip': '10.220.88.38', 'age': 91.0}
    ]
}
--------------------------------------------------
--------------------------------------------------
cisco4
{
    'facts': {
        'uptime': 71580600.0,
        'vendor': 'Cisco',
        'os_version': 'ISR Software (ARMV8EL_LINUX_IOSD-UNIVERSALK9_IAS-M), Version 16.12.3, RELEASE SOFTWARE (fc5)',
        'serial_number': 'FGL223392W1',
        'model': 'C1111-4P',
        'hostname': 'cisco4',
        'fqdn': 'cisco4.not set',
        'interface_list': [
            'GigabitEthernet0/0/0',
            'GigabitEthernet0/0/1',
            'GigabitEthernet0/1/0',
            'GigabitEthernet0/1/1',
            'GigabitEthernet0/1/2',
            'GigabitEthernet0/1/3',
            'Vlan1'
        ]
    },
    'arp_table': [
        {'interface': 'GigabitEthernet0/0/0', 'mac': '00:24:C4:E9:48:AE', 'ip': '10.220.88.1', 'age': 7.0},
        {'interface': 'GigabitEthernet0/0/0', 'mac': 'C8:9C:1D:EA:0E:B6', 'ip': '10.220.88.20', 'age': 163.0},
        {'interface': 'GigabitEthernet0/0/0', 'mac': 'A0:93:51:41:B7:80', 'ip': '10.220.88.22', 'age': 83.0},
        {'interface': 'GigabitEthernet0/0/0', 'mac': '50:2F:A8:B1:69:00', 'ip': '10.220.88.23', 'age': -1.0},
        {'interface': 'GigabitEthernet0/0/0', 'mac': '00:AA:FC:05:B5:13', 'ip': '10.220.88.28', 'age': 84.0},
        {'interface': 'GigabitEthernet0/0/0', 'mac': '00:AF:FC:9A:E4:9E', 'ip': '10.220.88.29', 'age': 199.0},
        {'interface': 'GigabitEthernet0/0/0', 'mac': '00:AB:FC:C0:F9:7C', 'ip': '10.220.88.30', 'age': 102.0},
        {'interface': 'GigabitEthernet0/0/0', 'mac': '00:AC:FC:59:97:F2', 'ip': '10.220.88.31', 'age': 28.0},
        {'interface': 'GigabitEthernet0/0/0', 'mac': '00:01:00:FF:00:01', 'ip': '10.220.88.37', 'age': 63.0},
        {'interface': 'GigabitEthernet0/0/0', 'mac': '00:02:00:FF:00:01', 'ip': '10.220.88.38', 'age': 179.0},
        {'interface': 'GigabitEthernet0/0/0', 'mac': 'EC:38:73:9E:2F:08', 'ip': '10.220.88.42', 'age': 9.0}
    ]
}
--------------------------------------------------

(py3_venv) [niroshen@norn19a napalm_example]$ ls
groups.yaml  hosts.yaml  napalm_arp.py  napalm_facts.py  napalm_lldp.py  nornir.out  nornir.yaml
(py3_venv) [niroshen@norn19a napalm_example]$
(py3_venv) [niroshen@norn19a napalm_example]$
(py3_venv) [niroshen@norn19a napalm_example]$ cat groups.yaml
---
cisco:
  platform: ios
  username: pyclass
  password: bogus
(py3_venv) [niroshen@norn19a napalm_example]$ cat napalm_arp.py
import os
from nornir import InitNornir
from nornir_napalm.plugins.tasks import napalm_get
from rich import print

nr = InitNornir(config_file="nornir.yaml")

# Code so automated tests will run properly
nr.inventory.groups["cisco"].password = os.environ["NORNIR_PASSWORD"]

results = nr.run(task=napalm_get, getters=["facts", "arp_table"])
print()
for k, v in results.items():
    print("-" * 50)
    print(k)
    print(v[0].result)
    print("-" * 50)
print()
(py3_venv) [niroshen@norn19a napalm_example]$ cat hosts.yaml
---
cisco3:
  hostname: cisco3.lasthop.io
  groups:
    - cisco

cisco4:
  hostname: cisco4.lasthop.io
  groups:
    - cisco
(py3_venv) [niroshen@norn19a napalm_example]$ ssh pyclass@cisco3.lasthop.io
(pyclass@cisco3.lasthop.io) Password:



cisco3#conf t
Enter configuration commands, one per line.  End with CNTL/Z.
cisco3(config)#exit
cisco3#exit
Connection to cisco3.lasthop.io closed.
(py3_venv) [niroshen@norn19a napalm_example]$
(py3_venv) [niroshen@norn19a napalm_example]$
(py3_venv) [niroshen@norn19a napalm_example]$ ls
groups.yaml  hosts.yaml  napalm_arp.py  napalm_facts.py  napalm_lldp.py  nornir.out  nornir.yaml
(py3_venv) [niroshen@norn19a napalm_example]$ cd ../enable/
(py3_venv) [niroshen@norn19a enable]$ ls
groups.yaml  hosts.yaml  napalm_config.py  nornir.yaml
(py3_venv) [niroshen@norn19a enable]$ cat groups.yaml
---
cisco:
  platform: ios
  username: test9
  password: bogus
  connection_options:
    napalm:
      extras:
        optional_args:
          secret: bogus
(py3_venv) [niroshen@norn19a enable]$ cd ../napalm_bgp
(py3_venv) [niroshen@norn19a napalm_bgp]$ ls
groups.yaml  hosts.yaml  napalm_bgp.py  nornir.yaml
(py3_venv) [niroshen@norn19a napalm_bgp]$ cat hosts.yaml
---
nxos1:
  hostname: nxos1.lasthop.io
  groups:
    - nxos

nxos2:
  hostname: nxos2.lasthop.io
  groups:
    - nxos
(py3_venv) [niroshen@norn19a napalm_bgp]$ cat groups.yaml
---
nxos:
  platform: nxos
  username: pyclass
  password: bogus
  port: 8443
(py3_venv) [niroshen@norn19a napalm_bgp]$ cat nornir.yaml
---
inventory:
  plugin: SimpleInventory
runner:
  plugin: threaded
  options:
    num_workers: 10
logging:
  log_file: nornir.out
(py3_venv) [niroshen@norn19a napalm_bgp]$ cat napalm_bgp.py
import os
from rich import print
from nornir import InitNornir
from nornir_napalm.plugins.tasks import napalm_get


nr = InitNornir(config_file="nornir.yaml")

# Code so automated tests will run properly
nr.inventory.groups["nxos"].password = os.environ["NORNIR_PASSWORD"]

results = nr.run(task=napalm_get, getters=["bgp_neighbors"])
print()
for k, v in results.items():
    print("-" * 50)
    print(k)
    print(v[0].result)
    print("-" * 50)
print()
(py3_venv) [niroshen@norn19a napalm_bgp]$
(py3_venv) [niroshen@norn19a napalm_bgp]$
(py3_venv) [niroshen@norn19a napalm_bgp]$ python napalm_bgp.py

--------------------------------------------------
nxos1
{'bgp_neighbors': {'global': {'router_id': '0.0.0.0', 'peers': {}}}}
--------------------------------------------------
--------------------------------------------------
nxos2
{'bgp_neighbors': {'global': {'router_id': '0.0.0.0', 'peers': {}}}}
--------------------------------------------------

(py3_venv) [niroshen@norn19a napalm_bgp]$
(py3_venv) [niroshen@norn19a napalm_bgp]$
(py3_venv) [niroshen@norn19a napalm_bgp]$
(py3_venv) [niroshen@norn19a napalm_bgp]$
