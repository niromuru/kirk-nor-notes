niroshen@norn19a.lasthop.io's password:
    ┌──────────────────────────────────────────────────────────────────────┐
    │                 • MobaXterm Personal Edition v26.2 •                 │
    │               (SSH client, X server and network tools)               │
    │                                                                      │
    │ ⮞ SSH session to niroshen@norn19a.lasthop.io                         │
    │   • Direct SSH      :  ✓                                             │
    │   • SSH compression :  ✓                                             │
    │   • SSH-browser     :  ✓                                             │
    │   • X11-forwarding  :  ✗  (disabled or not supported by server)      │
    │                                                                      │
    │ ⮞ For more info, ctrl+click on help or visit our website.            │
    └──────────────────────────────────────────────────────────────────────┘

   ,     #_
   ~\_  ####_        Amazon Linux 2023
  ~~  \_#####\
  ~~     \###|
  ~~       \#/ ___   https://aws.amazon.com/linux/amazon-linux-2023
   ~~       V~' '->
    ~~~         /
      ~~._.   _/
         _/ _/
       _/m/'
Last login: Thu Dec 31 23:16:17 2026 from 62.56.17.140
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$ sl
-bash: sl: command not found
(py3_venv) [niroshen@norn19a ~]$ ls
VENV            ansible-hosts.ini  config.yaml   config_old.yaml  kirk-nor-notes  nornir.log        notes             python-libs
ansible-extras  collateral         config2.yaml  inventory        netmiko_tools   nornir_inventory  ntc-template-old  tmp_ansible
(py3_venv) [niroshen@norn19a ~]$ ls collateral/
LICENSE    bonus1  class1  class3  class5  nornir3_changes.md  requirements-dev.txt  setup.cfg  tests.sh
README.md  bonus2  class2  class4  class6  other_examples      requirements.txt      tests
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$ mkdir kirk-nor-notes/bonus1
(py3_venv) [niroshen@norn19a ~]$ cp -r collateral/bonus1/collateral/* kirk-nor-notes/bonus1/
(py3_venv) [niroshen@norn19a ~]$ cd kirk-nor-notes/bonus1
(py3_venv) [niroshen@norn19a bonus1]$ ls
ansible_inventory   napalm_nxos_ssh      netmiko_multiline  netmiko_prompting  netmiko_ssh_proxy  transform_function
napalm_direct_task  netmiko_direct_task  netmiko_napalm     netmiko_ssh_keys   netmiko_telnet
(py3_venv) [niroshen@norn19a bonus1]$
(py3_venv) [niroshen@norn19a bonus1]$
(py3_venv) [niroshen@norn19a bonus1]$ cd ansible_inventory/
(py3_venv) [niroshen@norn19a ansible_inventory]$ ls
ansible_inventory.py  ansible_inventory2.py  config.yaml  group_vars  inventory.yaml
(py3_venv) [niroshen@norn19a ansible_inventory]$ cat config.yaml
---
inventory:
  plugin: AnsibleInventory
  options:
    hostsfile: "inventory.yaml"

logging:
  enabled: False
(py3_venv) [niroshen@norn19a ansible_inventory]$ cat inventory.yaml
---
all:
  children:
    eos:
      hosts:
        arista1:
          ansible_host: arista1.lasthop.io
        arista2:
          ansible_host: arista2.lasthop.io
        arista3:
          ansible_host: arista3.lasthop.io
        arista4:
          ansible_host: arista4.lasthop.io
    ios:
      hosts:
        cisco3:
          ansible_host: cisco3.lasthop.io
        cisco4:
          ansible_host: cisco4.lasthop.io
    nxos:
      hosts:
        nxos1:
          ansible_host: nxos1.lasthop.io
        nxos2:
          ansible_host: nxos2.lasthop.io
    junos:
      hosts:
        srx2:
          ansible_host: srx2.lasthop.io
(py3_venv) [niroshen@norn19a ansible_inventory]$ ls group_vars/
all.yaml  eos  ios.yaml  junos.yaml  nxos.yaml
(py3_venv) [niroshen@norn19a ansible_inventory]$ cat group_vars/all.yaml
---
username: pyclass
password: bogus
(py3_venv) [niroshen@norn19a ansible_inventory]$ cat group_vars/ios.yaml
---
platform: ios
connection_options:
  netmiko:
    platform: cisco_ios
    extras: {}
  napalm:
    extras:
      optional_args: {}
(py3_venv) [niroshen@norn19a ansible_inventory]$ cat group_vars/junos.yaml
---
platform: junos
connection_options:
  netmiko:
    platform: juniper_junos
    extras: {}
  napalm:
    extras:
      optional_args: {}
(py3_venv) [niroshen@norn19a ansible_inventory]$ cat group_vars/nxos.yaml
---
platform: nxos
connection_options:
  netmiko:
    platform: cisco_nxos
    extras: {}
  napalm:
    port: 8443
    extras:
      optional_args: {}

ntp_server: 1.2.3.4
dns_server: 8.8.8.8
(py3_venv) [niroshen@norn19a ansible_inventory]$ ls group_vars/eos/
connect.yaml  dns.yaml
(py3_venv) [niroshen@norn19a ansible_inventory]$ cat group_vars/eos/connect.yaml
---
platform: eos
connection_options:
  netmiko:
    platform: arista_eos
    extras:
      global_delay_factor: 5
  napalm:
    extras:
      optional_args: {}
(py3_venv) [niroshen@norn19a ansible_inventory]$ cat group_vars/eos/dns.yaml
---
dns1: 8.8.8.8
dns2: 8.8.4.4
(py3_venv) [niroshen@norn19a ansible_inventory]$
(py3_venv) [niroshen@norn19a ansible_inventory]$
(py3_venv) [niroshen@norn19a ansible_inventory]$
(py3_venv) [niroshen@norn19a ansible_inventory]$ ls
ansible_inventory.py  ansible_inventory2.py  config.yaml  group_vars  inventory.yaml
(py3_venv) [niroshen@norn19a ansible_inventory]$
(py3_venv) [niroshen@norn19a ansible_inventory]$
(py3_venv) [niroshen@norn19a ansible_inventory]$ ls
ansible_inventory.py  ansible_inventory2.py  config.yaml  group_vars  inventory.yaml
(py3_venv) [niroshen@norn19a ansible_inventory]$ cat ansible_inventory.py
import os
import pdbr  # noqa
from nornir import InitNornir
from nornir_netmiko import netmiko_send_command


def main():
    nr = InitNornir(config_file="config.yaml")
    nr = nr.filter(name="nxos1")
    # nxos = nr.inventory.hosts["nxos1"]
    # Fix so that automated tests will work properly
    nr.inventory.hosts["nxos1"].password = os.environ["NORNIR_PASSWORD"]
    agg_result = nr.run(
        task=netmiko_send_command, command_string="show run | i hostname"
    )
    print(agg_result["nxos1"].result)


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a ansible_inventory]$ python ansible_inventory.py
hostname nxos1

(py3_venv) [niroshen@norn19a ansible_inventory]$ vi ansible_inventory.py
(py3_venv) [niroshen@norn19a ansible_inventory]$ cat ansible_inventory.py
import os
import pdbr  # noqa
from nornir import InitNornir
from nornir_netmiko import netmiko_send_command


def main():
    nr = InitNornir(config_file="config.yaml")
    nr = nr.filter(name="nxos1")
    nxos = nr.inventory.hosts["nxos1"]
    pdbr.set_trace()
    # Fix so that automated tests will work properly
    nr.inventory.hosts["nxos1"].password = os.environ["NORNIR_PASSWORD"]
    agg_result = nr.run(
        task=netmiko_send_command, command_string="show run | i hostname"
    )
    print(agg_result["nxos1"].result)


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a ansible_inventory]$ python ansible_inventory.py
> /home/niroshen/kirk-nor-notes/bonus1/ansible_inventory/ansible_inventory.py(13)main()
     11     pdbr.set_trace()
     12     # Fix so that automated tests will work properly
---> 13     nr.inventory.hosts["nxos1"].password = os.environ["NORNIR_PASSWORD"]
     14     agg_result = nr.run(
     15         task=netmiko_send_command, command_string="show run | i hostname"

(Pdbr) n
> /home/niroshen/kirk-nor-notes/bonus1/ansible_inventory/ansible_inventory.py(14)main()
     12     # Fix so that automated tests will work properly
     13     nr.inventory.hosts["nxos1"].password = os.environ["NORNIR_PASSWORD"]
---> 14     agg_result = nr.run(
     15         task=netmiko_send_command, command_string="show run | i hostname"
     16     )

(Pdbr) dir()
['nr', 'nxos']
(Pdbr) nxos
Host: nxos1
(Pdbr) dir(nxos)
[
    '__bool__',
    '__class__',
    '__delattr__',
    '__dir__',
    '__doc__',
    '__eq__',
    '__format__',
    '__ge__',
    '__getattribute__',
    '__getitem__',
    '__getstate__',
    '__gt__',
    '__hash__',
    '__init__',
    '__init_subclass__',
    '__iter__',
    '__le__',
    '__len__',
    '__lt__',
    '__module__',
    '__ne__',
    '__new__',
    '__reduce__',
    '__reduce_ex__',
    '__repr__',
    '__setattr__',
    '__setitem__',
    '__sizeof__',
    '__slots__',
    '__str__',
    '__subclasshook__',
    '_get_connection_options_recursively',
    '_has_parent_group_by_name',
    '_has_parent_group_by_object',
    'close_connection',
    'close_connections',
    'connection_options',
    'connections',
    'data',
    'defaults',
    'dict',
    'extended_data',
    'extended_groups',
    'get',
    'get_connection',
    'get_connection_parameters',
    'groups',
    'has_parent_group',
    'hostname',
    'items',
    'keys',
    'name',
    'open_connection',
    'password',
    'platform',
    'port',
    'schema',
    'username',
    'values'
]
(Pdbr) nxos.items()
dict_items([('ntp_server', '1.2.3.4'), ('dns_server', '8.8.8.8')])
(Pdbr) nxos['ntp_server']
'1.2.3.4'
(Pdbr) nxos.password
'88newclass'
(Pdbr) nxos.platform
'nxos'
(Pdbr) nxos.connection_options
{}
(Pdbr) nxos.connection_options.extras
*** AttributeError: 'dict' object has no attribute 'extras'
(Pdbr) dir(nxos.connection_options)
[
    '__class__',
    '__class_getitem__',
    '__contains__',
    '__delattr__',
    '__delitem__',
    '__dir__',
    '__doc__',
    '__eq__',
    '__format__',
    '__ge__',
    '__getattribute__',
    '__getitem__',
    '__getstate__',
    '__gt__',
    '__hash__',
    '__init__',
    '__init_subclass__',
    '__ior__',
    '__iter__',
    '__le__',
    '__len__',
    '__lt__',
    '__ne__',
    '__new__',
    '__or__',
    '__reduce__',
    '__reduce_ex__',
    '__repr__',
    '__reversed__',
    '__ror__',
    '__setattr__',
    '__setitem__',
    '__sizeof__',
    '__str__',
    '__subclasshook__',
    'clear',
    'copy',
    'fromkeys',
    'get',
    'items',
    'keys',
    'pop',
    'popitem',
    'setdefault',
    'update',
    'values'
]
(Pdbr) nxos.connection_options.keys
<built-in method keys of dict object at 0x7fb28f154880>
(Pdbr) nxos.connection_options.keys()
dict_keys([])
(Pdbr)
dict_keys([])
(Pdbr)
dict_keys([])
(Pdbr)
dict_keys([])
(Pdbr) dir(nxos)
[
    '__bool__',
    '__class__',
    '__delattr__',
    '__dir__',
    '__doc__',
    '__eq__',
    '__format__',
    '__ge__',
    '__getattribute__',
    '__getitem__',
    '__getstate__',
    '__gt__',
    '__hash__',
    '__init__',
    '__init_subclass__',
    '__iter__',
    '__le__',
    '__len__',
    '__lt__',
    '__module__',
    '__ne__',
    '__new__',
    '__reduce__',
    '__reduce_ex__',
    '__repr__',
    '__setattr__',
    '__setitem__',
    '__sizeof__',
    '__slots__',
    '__str__',
    '__subclasshook__',
    '_get_connection_options_recursively',
    '_has_parent_group_by_name',
    '_has_parent_group_by_object',
    'close_connection',
    'close_connections',
    'connection_options',
    'connections',
    'data',
    'defaults',
    'dict',
    'extended_data',
    'extended_groups',
    'get',
    'get_connection',
    'get_connection_parameters',
    'groups',
    'has_parent_group',
    'hostname',
    'items',
    'keys',
    'name',
    'open_connection',
    'password',
    'platform',
    'port',
    'schema',
    'username',
    'values'
]
(Pdbr) nxos.port
(Pdbr) nxos.groups
[Group: nxos]
(Pdbr) nxos.data
{}
(Pdbr) nxos.open_connection
<bound method Host.open_connection of Host: nxos1>
(Pdbr) nxos.open_connection()
*** TypeError: Host.open_connection() missing 2 required positional arguments: 'connection' and 'configuration'
(Pdbr) nxos.get_connection_parameters()
<nornir.core.inventory.ConnectionOptions object at 0x7fb2897d7740>
(Pdbr) nxos.extended_data90
*** AttributeError: 'Host' object has no attribute 'extended_data90'
(Pdbr) nxos.extended_data()
{'ntp_server': '1.2.3.4', 'dns_server': '8.8.8.8'}
(Pdbr) nxos.data()
*** TypeError: 'dict' object is not callable
(Pdbr) nxos.hostname
'nxos1.lasthop.io'
(Pdbr) nxos.name
'nxos1'
(Pdbr) quit()
Traceback (most recent call last):
  File "/home/niroshen/kirk-nor-notes/bonus1/ansible_inventory/ansible_inventory.py", line 21, in <module>
    main()
  File "/home/niroshen/kirk-nor-notes/bonus1/ansible_inventory/ansible_inventory.py", line 14, in main
    agg_result = nr.run(
                 ^^
  File "/usr/lib64/python3.11/bdb.py", line 90, in trace_dispatch
    return self.dispatch_line(frame)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.11/bdb.py", line 115, in dispatch_line
    if self.quitting: raise BdbQuit
                      ^^^^^^^^^^^^^
bdb.BdbQuit
(py3_venv) [niroshen@norn19a ansible_inventory]$
(py3_venv) [niroshen@norn19a ansible_inventory]$
(py3_venv) [niroshen@norn19a ansible_inventory]$
(py3_venv) [niroshen@norn19a ansible_inventory]$ python ansible_inventory.py
> /home/niroshen/kirk-nor-notes/bonus1/ansible_inventory/ansible_inventory.py(13)main()
     11     pdbr.set_trace()
     12     # Fix so that automated tests will work properly
---> 13     nr.inventory.hosts["nxos1"].password = os.environ["NORNIR_PASSWORD"]
     14     agg_result = nr.run(
     15         task=netmiko_send_command, command_string="show run | i hostname"

(Pdbr) n
> /home/niroshen/kirk-nor-notes/bonus1/ansible_inventory/ansible_inventory.py(14)main()
     12     # Fix so that automated tests will work properly
     13     nr.inventory.hosts["nxos1"].password = os.environ["NORNIR_PASSWORD"]
---> 14     agg_result = nr.run(
     15         task=netmiko_send_command, command_string="show run | i hostname"
     16     )

(Pdbr) dir()
['nr', 'nxos']
(Pdbr) nxos.connection_options['netmiko']
*** KeyError: 'netmiko'
(Pdbr) nxos.connection_options()['netmiko']
*** TypeError: 'dict' object is not callable
(Pdbr) nxos.connection_options('netmiko')
*** TypeError: 'dict' object is not callable
(Pdbr) nxos.get_connection_parameters('netmiko')
<nornir.core.inventory.ConnectionOptions object at 0x7f529ebb9d50>
(Pdbr) nxos.get_connection_parameters('netmiko').items()
*** AttributeError: 'ConnectionOptions' object has no attribute 'items'
(Pdbr) ! netmiko = nxos.get_connection_parameters('netmiko')
*** IndentationError: unexpected indent
(Pdbr) !netmiko = nxos.get_connection_parameters('netmiko')
(Pdbr) netmiko
<nornir.core.inventory.ConnectionOptions object at 0x7f529ebbb3d0>
(Pdbr) netmiko.items()
*** AttributeError: 'ConnectionOptions' object has no attribute 'items'
(Pdbr) netmiko.extras
{}
(Pdbr) netmiko.platform
'cisco_nxos'
(Pdbr) netmiko.extras()
*** TypeError: 'dict' object is not callable
(Pdbr) netmiko.extras{}
*** SyntaxError: invalid syntax
(Pdbr) !napalm = nxos.get_connection_parameters('napalm')
(Pdbr) napalm.platform
'nxos'
(Pdbr) napalm.items()
*** AttributeError: 'ConnectionOptions' object has no attribute 'items'
(Pdbr) napalm.port
8443
(Pdbr) napalm.extras()
*** TypeError: 'dict' object is not callable
(Pdbr) napalm.extras['optional_args']
{}
(Pdbr) nxos._get_connection_options_recursively('netmiko').dict()
{'extras': {}, 'hostname': None, 'port': None, 'username': None, 'password': None, 'platform': 'cisco_nxos'}
(Pdbr) !print(nxos._get_connection_options_recursively('netmiko').dict())
{'extras': {}, 'hostname': None, 'port': None, 'username': None, 'password': None, 'platform': 'cisco_nxos'}
(Pdbr) !import pprint from pprint
*** SyntaxError: invalid syntax
(Pdbr) !print(nxos._get_connection_options_recursively('netmiko').dict()
*** SyntaxError: '(' was never closed
(Pdbr) nxos._get_connection_options_recursively('netmiko').dict()
{'extras': {}, 'hostname': None, 'port': None, 'username': None, 'password': None, 'platform': 'cisco_nxos'}
(Pdbr) nxos._get_connection_options_recursively('netmiko').items()
*** AttributeError: 'ConnectionOptions' object has no attribute 'items'
(Pdbr) nxos._get_connection_options_recursively('netmiko')['platform']
*** TypeError: 'ConnectionOptions' object is not subscriptable
(Pdbr) nxos._get_connection_options_recursively('netmiko').platform
'cisco_nxos'
(Pdbr) quit()
Traceback (most recent call last):
  File "/home/niroshen/kirk-nor-notes/bonus1/ansible_inventory/ansible_inventory.py", line 21, in <module>
    main()
  File "/home/niroshen/kirk-nor-notes/bonus1/ansible_inventory/ansible_inventory.py", line 14, in main
    agg_result = nr.run(
                 ^^
  File "/usr/lib64/python3.11/bdb.py", line 90, in trace_dispatch
    return self.dispatch_line(frame)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.11/bdb.py", line 115, in dispatch_line
    if self.quitting: raise BdbQuit
                      ^^^^^^^^^^^^^
bdb.BdbQuit
(py3_venv) [niroshen@norn19a ansible_inventory]$
(py3_venv) [niroshen@norn19a ansible_inventory]$
(py3_venv) [niroshen@norn19a ansible_inventory]$
(py3_venv) [niroshen@norn19a ansible_inventory]$ cat ansible_inventory2.py
import os
import pdbr  # noqa
from nornir import InitNornir


def main():
    nr = InitNornir(config_file="config.yaml")
    nr.inventory.hosts["nxos1"].password = os.environ["NORNIR_PASSWORD"]

    nxos = nr.inventory.hosts["nxos1"]  # noqa
    nxos_group = nr.inventory.groups["nxos"]  # noqa
    eos = nr.inventory.hosts["arista1"]  # noqa
    # pdbr.set_trace()


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a ansible_inventory]$ vi ansible_inventory2.py
(py3_venv) [niroshen@norn19a ansible_inventory]$
(py3_venv) [niroshen@norn19a ansible_inventory]$
(py3_venv) [niroshen@norn19a ansible_inventory]$ cat ansible_inventory2.py
import os
import pdbr  # noqa
from nornir import InitNornir


def main():
    nr = InitNornir(config_file="config.yaml")
    nr.inventory.hosts["nxos1"].password = os.environ["NORNIR_PASSWORD"]

    nxos = nr.inventory.hosts["nxos1"]  # noqa
    nxos_group = nr.inventory.groups["nxos"]  # noqa
    eos = nr.inventory.hosts["arista1"]  # noqa
    pdbr.set_trace()


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a ansible_inventory]$ python ansible_inventory2.py
None
> /home/niroshen/kirk-nor-notes/bonus1/ansible_inventory/ansible_inventory2.py(13)main()
     11     nxos_group = nr.inventory.groups["nxos"]  # noqa
     12     eos = nr.inventory.hosts["arista1"]  # noqa
---> 13     pdbr.set_trace()
     14
     15

(Pdbr) dir()
['__return__', 'eos', 'nr', 'nxos', 'nxos_group']
(Pdbr) eos._get_connection_options_recursively('netmiko')
<nornir.core.inventory.ConnectionOptions object at 0x7f16587d1620>
(Pdbr) eos._get_connection_options_recursively('netmiko').dict()
{'extras': {'global_delay_factor': 5}, 'hostname': None, 'port': None, 'username': None, 'password': None, 'platform': 'arista_eos'}
(Pdbr) eos._get_connection_options_recursively('netmiko').extras['global_delay_factor']
5
(Pdbr) eos._get_connection_options_recursively('netmiko').platform
'arista_eos'
(Pdbr) exit()
Traceback (most recent call last):
  File "/home/niroshen/kirk-nor-notes/bonus1/ansible_inventory/ansible_inventory2.py", line 17, in <module>
    main()
  File "/usr/lib64/python3.11/bdb.py", line 94, in trace_dispatch
    return self.dispatch_return(frame, arg)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.11/bdb.py", line 156, in dispatch_return
    if self.quitting: raise BdbQuit
                      ^^^^^^^^^^^^^
bdb.BdbQuit
(py3_venv) [niroshen@norn19a ansible_inventory]$
(py3_venv) [niroshen@norn19a ansible_inventory]$
(py3_venv) [niroshen@norn19a ansible_inventory]$
(py3_venv) [niroshen@norn19a ansible_inventory]$

