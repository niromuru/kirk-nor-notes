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
Last login: Tue Sep  8 05:51:01 2026 from 87.194.116.67
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$ ls
VENV            ansible-hosts.ini  config.yaml   config_old.yaml  kirk-nor-notes  nornir.log        notes          python-libs
ansible-extras  collateral         config2.yaml  inventory        netmiko_tools   nornir_inventory  ntc-templates  tmp_ansible
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$ tree kirk-nor-notes/
kirk-nor-notes/
├── README.md
├── class1
│   ├── core_inventory_objects
│   │   ├── defaults.yaml
│   │   ├── groups.yaml
│   │   └── hosts.yaml
│   ├── first_task
│   │   ├── hosts.yaml
│   │   ├── terminal.text
│   │   └── test_nr.py
│   ├── inventory_overview
│   │   ├── config.yaml
│   │   ├── hosts.yaml
│   │   └── norn1.py
│   ├── inventory_resolution
│   │   ├── defaults.yaml
│   │   ├── groups.yaml
│   │   └── hosts.yaml
│   └── run_method
│       ├── config.yaml
│       ├── example.py
│       ├── example_w_runner.py
│       └── hosts.yaml
├── class2
│   ├── configuration_options
│   │   ├── base_example.py
│   │   ├── base_example_cfg_file.py
│   │   ├── base_example_cfg_in_code.py
│   │   ├── config.yaml
│   │   ├── environment_vars.txt
│   │   ├── inventory.yaml
│   │   └── nornir.log
│   ├── exercise
│   │   ├── ex1
│   │   │   ├── 1a
│   │   │   │   ├── ex1a.py
│   │   │   │   ├── hosts.yaml
│   │   │   │   ├── nornir.log
│   │   │   │   └── terminal.txt
│   │   │   ├── 1b
│   │   │   │   ├── config.yaml
│   │   │   │   ├── ex1b.py
│   │   │   │   ├── hosts.yaml
│   │   │   │   ├── nornir.log
│   │   │   │   └── terminal.txt
│   │   │   ├── 1c
│   │   │   │   ├── env
│   │   │   │   ├── ex1c.py
│   │   │   │   ├── hosts.yaml
│   │   │   │   ├── nornir.log
│   │   │   │   └── terminal.txt
│   │   │   └── 1d
│   │   │       ├── config.yaml
│   │   │       ├── ex1d.py
│   │   │       ├── hosts.yaml
│   │   │       └── nornir.log
│   │   └── ex2
│   ├── failed_tasks
│   │   ├── config.yaml
│   │   ├── groups.yaml
│   │   ├── hosts.yaml
│   │   ├── nornir.log
│   │   └── raise_on_err.py
│   ├── netmiko_enable
│   │   ├── groups.yaml
│   │   ├── hosts.yaml
│   │   ├── netmiko_enable.py
│   │   └── nornir.yaml
│   ├── netmiko_save_config
│   │   ├── groups.yaml
│   │   ├── hosts.yaml
│   │   ├── netmiko_wrmem.py
│   │   └── nornir.yaml
│   ├── nornir_napalm_plugins
│   │   ├── enable
│   │   │   ├── groups.yaml
│   │   │   ├── hosts.yaml
│   │   │   ├── napalm_config.py
│   │   │   └── nornir.yaml
│   │   ├── napalm_bgp
│   │   │   ├── groups.yaml
│   │   │   ├── hosts.yaml
│   │   │   ├── napalm_bgp.py
│   │   │   ├── nornir.out
│   │   │   └── nornir.yaml
│   │   └── napalm_example
│   │       ├── groups.yaml
│   │       ├── hosts.yaml
│   │       ├── napalm_arp.py
│   │       ├── napalm_facts.py
│   │       ├── napalm_lldp.py
│   │       ├── nornir.out
│   │       └── nornir.yaml
│   ├── nornir_netmiko_plugins
│   │   ├── groups.yaml
│   │   ├── hosts.yaml
│   │   ├── netmiko_show_ip.py
│   │   ├── netmiko_show_ip_2.py
│   │   ├── nornir.out
│   │   └── nornir.yaml
│   └── results
│       ├── hosts.yaml
│       ├── ipdb.txt
│       ├── nornir.log
│       └── results_example.py
└── requirements.txt

24 directories, 82 files
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$ ls collateral/
LICENSE    bonus1  class1  class3  class5  nornir3_changes.md  requirements-dev.txt  setup.cfg  tests.sh
README.md  bonus2  class2  class4  class6  other_examples      requirements.txt      tests
(py3_venv) [niroshen@norn19a ~]$ ls collateral/class3
collateral  exercises
(py3_venv) [niroshen@norn19a ~]$ mkdir kirk-nor-notes/class3
(py3_venv) [niroshen@norn19a ~]$ cp -r collateral/class3/collateral/ kirk-nor-notes/class3
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$ ls -l kirk-nor-notes/class3
total 0
drwxr-xr-x. 8 niroshen niroshen 164 Sep 13 01:07 collateral
(py3_venv) [niroshen@norn19a ~]$ ls -l kirk-nor-notes/class3/collateral/
total 0
drwxr-xr-x. 2 niroshen niroshen 124 Sep 13 01:07 inventory_filtering
drwxr-xr-x. 2 niroshen niroshen 122 Sep 13 01:07 inventory_preference
drwxr-xr-x. 2 niroshen niroshen  62 Sep 13 01:07 napalm_getters
drwxr-xr-x. 2 niroshen niroshen  45 Sep 13 01:07 netmiko_textfsm
drwxr-xr-x. 2 niroshen niroshen  43 Sep 13 01:07 nornir_pdb
drwxr-xr-x. 2 niroshen niroshen 121 Sep 13 01:07 resolution_and_preference_extras
(py3_venv) [niroshen@norn19a ~]$ ls -l kirk-nor-notes/class2
total 0
drwxr-xr-x. 2 niroshen niroshen 183 Sep  5 23:08 configuration_options
drwxr-xr-x. 4 niroshen niroshen  28 Sep  8 03:46 exercise
drwxr-xr-x. 2 niroshen niroshen 103 Sep  7 20:15 failed_tasks
drwxr-xr-x. 2 niroshen niroshen  87 Sep  5 10:11 netmiko_enable
drwxr-xr-x. 2 niroshen niroshen  86 Sep  5 10:11 netmiko_save_config
drwxr-xr-x. 5 niroshen niroshen  60 Sep  5 10:11 nornir_napalm_plugins
drwxr-xr-x. 2 niroshen niroshen 134 Sep  6 00:37 nornir_netmiko_plugins
drwxr-xr-x. 2 niroshen niroshen  84 Sep  6 00:01 results
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$ cd kirk-nor-notes/class3
(py3_venv) [niroshen@norn19a class3]$ ls
collateral
(py3_venv) [niroshen@norn19a class3]$ cp -r collateral/* .
(py3_venv) [niroshen@norn19a class3]$ ls
collateral  inventory_filtering  inventory_preference  napalm_getters  netmiko_textfsm  nornir_pdb  resolution_and_preference_extras
(py3_venv) [niroshen@norn19a class3]$
(py3_venv) [niroshen@norn19a class3]$
(py3_venv) [niroshen@norn19a class3]$ rmdir -r collateral/
rmdir: invalid option -- 'r'
Try 'rmdir --help' for more information.
(py3_venv) [niroshen@norn19a class3]$ rmdir -r collateral
rmdir: invalid option -- 'r'
Try 'rmdir --help' for more information.
(py3_venv) [niroshen@norn19a class3]$ rmdir collateral
rmdir: failed to remove 'collateral': Directory not empty
(py3_venv) [niroshen@norn19a class3]$ rmdir -r collateral
rmdir: invalid option -- 'r'
Try 'rmdir --help' for more information.
(py3_venv) [niroshen@norn19a class3]$ rmdir --help
Usage: rmdir [OPTION]... DIRECTORY...
Remove the DIRECTORY(ies), if they are empty.

      --ignore-fail-on-non-empty
                  ignore each failure that is solely because a directory
                    is non-empty
  -p, --parents   remove DIRECTORY and its ancestors; e.g., 'rmdir -p a/b/c' is
                    similar to 'rmdir a/b/c a/b a'
  -v, --verbose   output a diagnostic for every directory processed
      --help     display this help and exit
      --version  output version information and exit

GNU coreutils online help: <https://www.gnu.org/software/coreutils/>
Report any translation bugs to <https://translationproject.org/team/>
Full documentation <https://www.gnu.org/software/coreutils/rmdir>
or available locally via: info '(coreutils) rmdir invocation'
(py3_venv) [niroshen@norn19a class3]$ rm -r collateral/*
(py3_venv) [niroshen@norn19a class3]$ rmdir collateral
(py3_venv) [niroshen@norn19a class3]$ ls
inventory_filtering  inventory_preference  napalm_getters  netmiko_textfsm  nornir_pdb  resolution_and_preference_extras
(py3_venv) [niroshen@norn19a class3]$
(py3_venv) [niroshen@norn19a class3]$
(py3_venv) [niroshen@norn19a class3]$
(py3_venv) [niroshen@norn19a class3]$ cd inventory_preference/
(py3_venv) [niroshen@norn19a inventory_preference]$ ls
config.yaml  defaults.yaml  groups.yaml  hosts.yaml  inv_pref.py  inv_pref.txt
(py3_venv) [niroshen@norn19a inventory_preference]$ cat config.yaml
---
inventory:
    plugin: SimpleInventory
    options:
        host_file: "hosts.yaml"
        group_file: "groups.yaml"
        defaults_file: "defaults.yaml"

logging:
  log_file: nornir.out
(py3_venv) [niroshen@norn19a inventory_preference]$ cat defaults.yaml
---
password: forgotmypassword
data:
  somevar: slowcar
  somevar1: snowy
  somevar2: python
(py3_venv) [niroshen@norn19a inventory_preference]$ cat groups.yaml
---
ios:
  password: cisco123
  data:
    somevar: neato
    somevar1: cool

eos:
  password: password
  data:
    somevar: racecar
    somevar1: turbo

sea:
  password: 12345678
  data:
    somevar: rainy
    somevar1: cloudy
(py3_venv) [niroshen@norn19a inventory_preference]$ cat hosts.yaml
---
cisco3:
  hostname: cisco3
  password: strongpass
  groups:
    - ios
    - sea

arista1:
  hostname: arista1
  groups:
    - sea
    - eos

arista2:
  hostname: arista2
  data:
    somevar: taco
    somevar1: salsa
  groups:
    - eos
(py3_venv) [niroshen@norn19a inventory_preference]$ ls
config.yaml  defaults.yaml  groups.yaml  hosts.yaml  inv_pref.py  inv_pref.txt
(py3_venv) [niroshen@norn19a inventory_preference]$ cat inv_pref.txt
$ python inv_pref.py
{'cisco3': Host: cisco3, 'arista1': Host: arista1, 'arista2': Host: arista2}
{'ios': Group: ios, 'eos': Group: eos, 'sea': Group: sea}
--Return--
None
> /home/carl/nornir_inventory_pref/inv_pref.py(9)main()
      8     print(nr.inventory.groups)
----> 9     import ipdb; ipdb.set_trace()
     10

ipdb> nr.inventory.hosts['arista1']
Host: arista1
ipdb> nr.inventory.hosts['arista1'].password
'12345678'
ipdb> nr.inventory.hosts['arista1'].data
{}
ipdb> nr.inventory.hosts['arista2'].data
{'somevar': 'taco', 'somevar1': 'salsa'}
ipdb> nr.inventory.hosts['arista1'].items()
dict_items([('somevar', 'rainy'), ('somevar1', 'cloudy'), ('somevar2', 'python')])
ipdb> dir(nr.inventory.hosts['arista1'])
['__bool__', '__class__', '__delattr__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getitem__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__iter__', '__le__', '__len__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__setitem__', '__sizeof__', '__slots__', '__str__', '__subclasshook__', '_get_connection_options_recursively', '_has_parent_group_by_name', '_has_parent_group_by_object', '_resolve_data', 'close_connection', 'close_connections', 'connection_options', 'connections', 'data', 'defaults', 'dict', 'get', 'get_connection', 'get_connection_parameters', 'get_connection_state', 'groups', 'has_parent_group', 'hostname', 'items', 'keys', 'name', 'open_connection', 'password', 'platform', 'port', 'username', 'values']
ipdb> nr.inventory.hosts['arista1']._resolve_data()
{'somevar': 'rainy', 'somevar1': 'cloudy', 'somevar2': 'python'}
ipdb>
(py3_venv) [niroshen@norn19a inventory_preference]$
(py3_venv) [niroshen@norn19a inventory_preference]$
(py3_venv) [niroshen@norn19a inventory_preference]$
(py3_venv) [niroshen@norn19a inventory_preference]$ ls
config.yaml  defaults.yaml  groups.yaml  hosts.yaml  inv_pref.py  inv_pref.txt
(py3_venv) [niroshen@norn19a inventory_preference]$
(py3_venv) [niroshen@norn19a inventory_preference]$
(py3_venv) [niroshen@norn19a inventory_preference]$ cat inv_pref.py
import pdbr  # noqa
from rich import print
from nornir import InitNornir


def main():
    nr = InitNornir(config_file="config.yaml")
    print(nr.inventory.hosts)
    print(nr.inventory.groups)
    # pdbr.set_trace()


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a inventory_preference]$ vi inv_pref.py
(py3_venv) [niroshen@norn19a inventory_preference]$
(py3_venv) [niroshen@norn19a inventory_preference]$
(py3_venv) [niroshen@norn19a inventory_preference]$ cat inv_pref.py
import pdbr  # noqa
from rich import print
from nornir import InitNornir


def main():
    nr = InitNornir(config_file="config.yaml")
    print(nr.inventory.hosts)
    print(nr.inventory.groups)
    pdbr.set_trace()


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a inventory_preference]$ python inv_pref.py
{'cisco3': Host: cisco3, 'arista1': Host: arista1, 'arista2': Host: arista2}
{'ios': Group: ios, 'eos': Group: eos, 'sea': Group: sea}
None
> /home/niroshen/kirk-nor-notes/class3/inventory_preference/inv_pref.py(10)main()
      8     print(nr.inventory.hosts)
      9     print(nr.inventory.groups)
---> 10     pdbr.set_trace()
     11
     12

(Pdbr) nr.inventory.hosts['arista1']
Host: arista1
(Pdbr) dir(nr.inventory.hosts['arista1'])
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
(Pdbr) dir(nr.inventory.hosts['arista1']).items
*** AttributeError: 'list' object has no attribute 'items'
(Pdbr) dir(nr.inventory.hosts['arista1']).items90
*** AttributeError: 'list' object has no attribute 'items90'
(Pdbr) dir(nr.inventory.hosts['arista1']).items()
*** AttributeError: 'list' object has no attribute 'items'
(Pdbr) nr.inventory.hosts['arista1'].items()
dict_items([('somevar', 'rainy'), ('somevar1', 'cloudy'), ('somevar2', 'python')])
(Pdbr)
dict_items([('somevar', 'rainy'), ('somevar1', 'cloudy'), ('somevar2', 'python')])
(Pdbr)
dict_items([('somevar', 'rainy'), ('somevar1', 'cloudy'), ('somevar2', 'python')])
(Pdbr) nr.inventory.hosts['arista1']hostname
*** SyntaxError: invalid syntax
(Pdbr) nr.inventory.hosts['arista1'].hostname
'arista1'
(Pdbr) nr.inventory.hosts['arista1'].password
12345678
(Pdbr) nr.inventory.hosts['arista1'].groups
[Group: sea, Group: eos]
(Pdbr) nr.inventory.hosts['arista1'].keys()
dict_keys(['somevar', 'somevar1', 'somevar2'])
(Pdbr) type(nr.inventory.hosts['arista1'].keys())
<class 'dict_keys'>
(Pdbr) nr.inventory.hosts['arista1'].data
{}
(Pdbr) nr.inventory.hosts['arista2'].data
{'somevar': 'taco', 'somevar1': 'salsa'}
(Pdbr) nr.inventory.hosts['arista2'].items
<bound method Host.items of Host: arista2>
(Pdbr) h

Documented commands (type help <topic>):
========================================
EOF        cont      help        log       q                source     up
a          context   i           longlist  quit             sql        v
alias      continue  ia          n         r                src        varstree
args       d         ignore      next      restart          step       vt
b          debug     inspect     p         return           syn        w
break      diff      inspectall  pdef      retval           syntax     whatis
bt         disable   interact    pdoc      run              tbreak     where
c          display   j           pfile     rv               u          whereami
cl         down      jump        pinfo     s                unalias
clear      enable    l           pinfo2    search           undisplay
commands   exit      list        pp        skip_hidden      unt
condition  h         ll          psource   skip_predicates  until

Miscellaneous help topics:
==========================
exec  pdb

╭─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
│ Visit https://github.com/cansarigol/pdbr for more!                                                                                              │
╰─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
(Pdbr) e
*** NameError: name 'e' is not defined
(Pdbr) exit
Traceback (most recent call last):
  File "/home/niroshen/kirk-nor-notes/class3/inventory_preference/inv_pref.py", line 14, in <module>
    main()
  File "/usr/lib64/python3.11/bdb.py", line 94, in trace_dispatch
    return self.dispatch_return(frame, arg)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.11/bdb.py", line 156, in dispatch_return
    if self.quitting: raise BdbQuit
                      ^^^^^^^^^^^^^
bdb.BdbQuit
(py3_venv) [niroshen@norn19a inventory_preference]$ python inv_pref.py
{'cisco3': Host: cisco3, 'arista1': Host: arista1, 'arista2': Host: arista2}
{'ios': Group: ios, 'eos': Group: eos, 'sea': Group: sea}
None
> /home/niroshen/kirk-nor-notes/class3/inventory_preference/inv_pref.py(10)main()
      8     print(nr.inventory.hosts)
      9     print(nr.inventory.groups)
---> 10     pdbr.set_trace()
     11
     12

(Pdbr) quit
Traceback (most recent call last):
  File "/home/niroshen/kirk-nor-notes/class3/inventory_preference/inv_pref.py", line 14, in <module>
    main()
  File "/usr/lib64/python3.11/bdb.py", line 94, in trace_dispatch
    return self.dispatch_return(frame, arg)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.11/bdb.py", line 156, in dispatch_return
    if self.quitting: raise BdbQuit
                      ^^^^^^^^^^^^^
bdb.BdbQuit
(py3_venv) [niroshen@norn19a inventory_preference]$
(py3_venv) [niroshen@norn19a inventory_preference]$
(py3_venv) [niroshen@norn19a inventory_preference]$ ls
config.yaml  defaults.yaml  groups.yaml  hosts.yaml  inv_pref.py  inv_pref.txt  nornir.out
(py3_venv) [niroshen@norn19a inventory_preference]$ cp inv_pref.py inv_pref_pdb.py
(py3_venv) [niroshen@norn19a inventory_preference]$ vi inv_pref_pdb.py
(py3_venv) [niroshen@norn19a inventory_preference]$ python inv_pref_pdb.py
{'cisco3': Host: cisco3, 'arista1': Host: arista1, 'arista2': Host: arista2}
{'ios': Group: ios, 'eos': Group: eos, 'sea': Group: sea}
--Return--
> /home/niroshen/kirk-nor-notes/class3/inventory_preference/inv_pref_pdb.py(10)main()->None
-> pdb.set_trace()
(Pdb) h

Documented commands (type help <topic>):
========================================
EOF    c          d        h         list      q        rv       undisplay
a      cl         debug    help      ll        quit     s        unt
alias  clear      disable  ignore    longlist  r        source   until
args   commands   display  interact  n         restart  step     up
b      condition  down     j         next      return   tbreak   w
break  cont       enable   jump      p         retval   u        whatis
bt     continue   exit     l         pp        run      unalias  where

Miscellaneous help topics:
==========================
exec  pdb

(Pdb) quit
Traceback (most recent call last):
  File "/home/niroshen/kirk-nor-notes/class3/inventory_preference/inv_pref_pdb.py", line 14, in <module>
    main()
  File "/usr/lib64/python3.11/bdb.py", line 94, in trace_dispatch
    return self.dispatch_return(frame, arg)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.11/bdb.py", line 156, in dispatch_return
    if self.quitting: raise BdbQuit
                      ^^^^^^^^^^^^^
bdb.BdbQuit
(py3_venv) [niroshen@norn19a inventory_preference]$
(py3_venv) [niroshen@norn19a inventory_preference]$
(py3_venv) [niroshen@norn19a inventory_preference]$ python
Python 3.11.16 (main, Aug 24 2026, 00:00:00) [GCC 11.5.0 20240719 (Red Hat 11.5.0-5)] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> import pdb
>>> quit()
(py3_venv) [niroshen@norn19a inventory_preference]$
(py3_venv) [niroshen@norn19a inventory_preference]$
(py3_venv) [niroshen@norn19a inventory_preference]$
(py3_venv) [niroshen@norn19a inventory_preference]$
:wq

