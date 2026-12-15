a:wq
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
Last login: Sun Sep 13 01:44:08 2026 from 80.177.207.80
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$ cd kirk-nor-notes/
(py3_venv) [niroshen@norn19a kirk-nor-notes]$ cd class3
(py3_venv) [niroshen@norn19a class3]$ ls
inventory_filtering  inventory_preference  my_terminal_logs  napalm_getters  netmiko_textfsm  nornir_pdb  resolution_and_preference_extras
(py3_venv) [niroshen@norn19a class3]$
(py3_venv) [niroshen@norn19a class3]$
(py3_venv) [niroshen@norn19a class3]$ cd inventory_filtering/
(py3_venv) [niroshen@norn19a inventory_filtering]$ ls
config.yaml  defaults.yaml  filtering.py  filtering.txt  groups.yaml  hosts.yaml
(py3_venv) [niroshen@norn19a inventory_filtering]$ cat config.yaml
inventory:
  plugin: SimpleInventory
  options:
    host_file: "hosts.yaml"
    group_file: "groups.yaml"
    defaults_file: "defaults.yaml"
(py3_venv) [niroshen@norn19a inventory_filtering]$ cat hosts.yaml
---
cisco3:
    hostname: cisco3.lasthop.io
    groups:
      - ios

cisco4:
    hostname: cisco4.lasthop.io
    platform: cisco_ios
    groups:
      - ios

nxos1:
    hostname: nxos1.lasthop.io
    data:
        role: somerole
    groups:
      - nxos
      - sea

nxos2:
    hostname: nxos2.lasthop.io
    groups:
      - nxos

arista3:
    hostname: arista3.lasthop.io
    groups:
      - eos

arista4:
    hostname: arista4.lasthop.io
    port: 22
    groups:
      - eos
(py3_venv) [niroshen@norn19a inventory_filtering]$ cat groups.yaml
---
sea: {}

ios:
  connection_options:
    netmiko:
      platform: cisco_ios

nxos: {}

eos:
  platform: arista_eos
(py3_venv) [niroshen@norn19a inventory_filtering]$ ls
config.yaml  defaults.yaml  filtering.py  filtering.txt  groups.yaml  hosts.yaml
(py3_venv) [niroshen@norn19a inventory_filtering]$  cat filtering.py
from nornir import InitNornir
from nornir.core.filter import F  # noqa


def main():
    nr = InitNornir(config_file="config.yaml")
    print(nr)
    # import pdbr
    # pdbr.set_trace()


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a inventory_filtering]$ vi filtering.py
(py3_venv) [niroshen@norn19a inventory_filtering]$ python filtering.py
<nornir.core.Nornir object at 0x7f66b9f0cf50>
None
> /home/niroshen/kirk-nor-notes/class3/inventory_filtering/filtering.py(9)main()
      7     print(nr)
      8     import pdbr
----> 9     pdbr.set_trace()
     10
     11

(Pdbr) nr.inventory.host
*** AttributeError: 'Inventory' object has no attribute 'host'
(Pdbr) nr.inventory.hosts
{'cisco3': Host: cisco3, 'cisco4': Host: cisco4, 'nxos1': Host: nxos1, 'nxos2': Host: nxos2, 'arista3': Host: arista3, 'arista4': Host: arista4}
(Pdbr) nr.inventory.groups
{'sea': Group: sea, 'ios': Group: ios, 'nxos': Group: nxos, 'eos': Group: eos}
(Pdbr) nr.inventory.default
*** AttributeError: 'Inventory' object has no attribute 'default'
(Pdbr) nr.inventory.defaults
<nornir.core.inventory.Defaults object at 0x7f66b6b012a0>
(Pdbr) dir(nr.inventory)
[
    '__class__',
    '__delattr__',
    '__dir__',
    '__doc__',
    '__eq__',
    '__format__',
    '__ge__',
    '__getattribute__',
    '__getstate__',
    '__gt__',
    '__hash__',
    '__init__',
    '__init_subclass__',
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
    '__sizeof__',
    '__slots__',
    '__str__',
    '__subclasshook__',
    'children_of_group',
    'defaults',
    'dict',
    'filter',
    'groups',
    'hosts',
    'schema'
]
(Pdbr)
[
    '__class__',
    '__delattr__',
    '__dir__',
    '__doc__',
    '__eq__',
    '__format__',
    '__ge__',
    '__getattribute__',
    '__getstate__',
    '__gt__',
    '__hash__',
    '__init__',
    '__init_subclass__',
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
    '__sizeof__',
    '__slots__',
    '__str__',
    '__subclasshook__',
    'children_of_group',
    'defaults',
    'dict',
    'filter',
    'groups',
    'hosts',
    'schema'
]
(Pdbr) dir(nr.inventory.hosts)
[
    '__annotations__',
    '__class__',
    '__class_getitem__',
    '__contains__',
    '__delattr__',
    '__delitem__',
    '__dict__',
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
    '__module__',
    '__ne__',
    '__new__',
    '__or__',
    '__orig_bases__',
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
    '__weakref__',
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
(Pdbr) nr.inventory.hosts.items
<built-in method items of Hosts object at 0x7f66b6b01370>
(Pdbr) nr.inventory.hosts.items()
dict_items([('cisco3', Host: cisco3), ('cisco4', Host: cisco4), ('nxos1', Host: nxos1), ('nxos2', Host: nxos2), ('arista3', Host: arista3),
('arista4', Host: arista4)])
(Pdbr) nr.inventory.hosts.items['arista']
*** TypeError: 'builtin_function_or_method' object is not subscriptable
(Pdbr) nr.inventory.hosts.items['arista3']
*** TypeError: 'builtin_function_or_method' object is not subscriptable
(Pdbr) nr.inventory.hosts.['arista3']
*** SyntaxError: invalid syntax
(Pdbr) nr.inventory.hosts['arista3']
Host: arista3
(Pdbr) nr.inventory.hosts['arista3'].Host
*** AttributeError: 'Host' object has no attribute 'Host'
(Pdbr) dir(nr.inventory.hosts['arista3'])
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
(Pdbr) nr.inventory.hosts['arista3']['Host']
*** KeyError: 'Host'
(Pdbr) nr.inventory.hosts['arista3'][Host]
*** NameError: name 'Host' is not defined
(Pdbr) nr.inventory.hosts['arista3']
Host: arista3
(Pdbr) nr.inventory.hosts['arista3'][0]
*** KeyError: 0
(Pdbr) nr.inventory.hosts['arista3'].keys()
dict_keys([])
(Pdbr) nr.inventory.hosts['arista3']
Host: arista3
(Pdbr) dir(nr.inventory.hosts['arista3'])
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
(Pdbr) type(nr.inventory.hosts['arista3'])
<class 'nornir.core.inventory.Host'>
(Pdbr) nr.inventory.hosts['arista3'].items()
dict_items([])
(Pdbr) nr.inventory.hosts['arista3'].name
'arista3'
(Pdbr) nr.inventory.hosts['arista3']
Host: arista3
(Pdbr) nr.inventory.hosts['arista3'].hostname
'arista3.lasthop.io'
(Pdbr) arista3 = nr.filter(name='arista3')
(Pdbr) arista3
<nornir.core.Nornir object at 0x7f66ae542410>
(Pdbr) arista3.inventory.hosts
{'arista3': Host: arista3}
(Pdbr) arista_eos = nr.filter(platform='arisa_eos')
(Pdbr) cat groups.yaml
*** SyntaxError: invalid syntax
(Pdbr) arista_eos.inventory.hosts
{}
(Pdbr) arista_eos = nr.filter(platform='arista_eos')
(Pdbr) arista_eos.inventory.hosts
{'arista3': Host: arista3, 'arista4': Host: arista4}
(Pdbr)
{'arista3': Host: arista3, 'arista4': Host: arista4}
(Pdbr) arista_eos = nr.filter(platform='arista_eos').(port=22)
*** SyntaxError: invalid syntax
(Pdbr) arista_eos = nr.filter(platform='arista_eos').filter(port=22)
(Pdbr) arista_eos.inventory.hosts
{'arista4': Host: arista4}
(Pdbr)
{'arista4': Host: arista4}
(Pdbr)
{'arista4': Host: arista4}
(Pdbr)
{'arista4': Host: arista4}
(Pdbr)
{'arista4': Host: arista4}
(Pdbr) cisco_ios = nr.filter(platform='cisco_ios')
(Pdbr) cisco_ios.inventory.hosts
{'cisco4': Host: cisco4}
(Pdbr) #######################################################################
*** SyntaxError: invalid syntax
(Pdbr) cisco_group = nr.filter(F(groups_contains="ios"))
(Pdbr) cisco_group.inventory.hosts
{}
(Pdbr) cisco_group = nr.filter(F(groups__contains="ios"))
(Pdbr) cisco_group.inventory.hosts
{'cisco3': Host: cisco3, 'cisco4': Host: cisco4}
(Pdbr) cisco_group = nr.filter(F(groups__contains="ios") & F(hostname__contains="cisco3"))
(Pdbr) cisco_group.inventory.hosts
{'cisco3': Host: cisco3}
(Pdbr)
{'cisco3': Host: cisco3}
(Pdbr) nxos = nr.filter(F(groups__contains="nxos") & F(groups__contains="sea"))
(Pdbr) nxos.inventory.hosts
{'nxos1': Host: nxos1}
(Pdbr) nxos = nr.filter(F(groups__contains="nxos") & ~F(groups__contains="sea"))
(Pdbr) nxos.inventory.hosts
{'nxos2': Host: nxos2}
(Pdbr) nxos = nr.filter(F(groups__contains="nxos") | F(groups__contains="sea"))
(Pdbr) nxos.inventory.hosts
{'nxos1': Host: nxos1, 'nxos2': Host: nxos2}
(Pdbr) quit()
Traceback (most recent call last):
  File "/home/niroshen/kirk-nor-notes/class3/inventory_filtering/filtering.py", line 13, in <module>
    main()
  File "/usr/lib64/python3.11/bdb.py", line 94, in trace_dispatch
    return self.dispatch_return(frame, arg)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.11/bdb.py", line 156, in dispatch_return
    if self.quitting: raise BdbQuit
                      ^^^^^^^^^^^^^
bdb.BdbQuit
(py3_venv) [niroshen@norn19a inventory_filtering]$
(py3_venv) [niroshen@norn19a inventory_filtering]$
(py3_venv) [niroshen@norn19a inventory_filtering]$
(py3_venv) [niroshen@norn19a inventory_filtering]$
(py3_venv) [niroshen@norn19a inventory_filtering]$ cd..
-bash: cd..: command not found
(py3_venv) [niroshen@norn19a inventory_filtering]$ cd ..
(py3_venv) [niroshen@norn19a class3]$ ls
inventory_filtering  inventory_preference  my_terminal_logs  napalm_getters  netmiko_textfsm  nornir_pdb  resolution_and_preference_extras
(py3_venv) [niroshen@norn19a class3]$ ls my_terminal_logs/
01_inventory_resolution
