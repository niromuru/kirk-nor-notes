Pre-authentication banner message from server:
| Ubuntu 24.04.4 LTS
| ************************************************************************
| ************************************************************************
| ** *                                                                * **
| ** *                                                                * **
| ** *                            WARNING                             * **
| ** *                                                                * **
| ** *              You have accessed a private network.              * **
| ** *      You are required to have personal authorisation from      * **
| ** *    the system administrator before you use this device and     * **
| ** *      you are strictly limited to the use set out in that       * **
| ** *                     written authorisation.                     * **
| ** *    Unauthorised access or use of this device is prohibited.    * **
| ** *                                                                * **
| ** *    Unauthorised access or misuse of a computer constitutes     * **
| ** *       an offence under the Computer Misuse Act of 1990.        * **
| ** *                                                                * **
| ** *                                                                * **
| ************************************************************************
| ************************************************************************
|
End of banner message from server
murugin4@mnct0-luas-vm-101's password:
    ┌──────────────────────────────────────────────────────────────────────┐
    │                 • MobaXterm Personal Edition v25.2 •                 │
    │               (SSH client, X server and network tools)               │
    │                                                                      │
    │ ⮞ SSH session to murugin4@mnct0-luas-vm-101.uk.pri.o2.com            │
    │   • Direct SSH      :  ✓                                             │
    │   • SSH compression :  ✓                                             │
    │   • SSH-browser     :  ✓                                             │
    │   • X11-forwarding  :  ✓  (remote display is forwarded through SSH)  │
    │                                                                      │
    │ ⮞ For more info, ctrl+click on help or visit our website.            │
    └──────────────────────────────────────────────────────────────────────┘

Welcome to Ubuntu 24.04.4 LTS (GNU/Linux 6.8.0-138-generic x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro

 System information as of Mon 14 Sep 11:54:00 UTC 2026

  System load:  0.0                Processes:              229
  Usage of /:   79.4% of 97.87GB   Users logged in:        0
  Memory usage: 2%                 IPv4 address for ens19: 10.99.1.13
  Swap usage:   0%

 * Canonical Workshop gives developers fast, composable, reproducible, and
   secure developer environments that are perfect for agentic workflows.

   https://ubuntu.com/workshop

Expanded Security Maintenance for Applications is not enabled.

9 updates can be applied immediately.
To see these additional updates run: apt list --upgradable

5 additional security updates can be applied with ESM Apps.
Learn more about enabling ESM Apps service at https://ubuntu.com/esm


*** System restart required ***
Last login: Mon Sep 14 09:46:21 2026 from 172.17.77.36
murugin4@mnct0-luas-vm-101:~$
murugin4@mnct0-luas-vm-101:~$
murugin4@mnct0-luas-vm-101:~$
murugin4@mnct0-luas-vm-101:~$ ssh niroshen@norn19a.lasthop.io
niroshen@norn19a.lasthop.io's password:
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
Last login: Mon Sep 14 02:46:43 2026 from 87.194.116.67
(py3_venv) [niroshen@norn19a ~]$ cd kirk-nor-notes/class3
(py3_venv) [niroshen@norn19a class3]$ ls
inventory_filtering  inventory_preference  my_terminal_logs  napalm_getters  netmiko_textfsm  nornir_pdb  resolution_and_preference_extras
(py3_venv) [niroshen@norn19a class3]$ ls -l my_terminal_logs/
total 52
-rw-r--r--. 1 niroshen niroshen 23548 Sep 13 02:11 02_inventory_resolution.log
-rw-r--r--. 1 niroshen niroshen 13317 Sep 13 20:41 03_inventory_filtering.log
-rw-r--r--. 1 niroshen niroshen  9839 Sep 14 03:01 04_resolution_and_preference_extras.log
(py3_venv) [niroshen@norn19a class3]$ cd nornir_pdb/
(py3_venv) [niroshen@norn19a nornir_pdb]$ ls
config.yaml  nr_test.py
(py3_venv) [niroshen@norn19a nornir_pdb]$
(py3_venv) [niroshen@norn19a nornir_pdb]$
(py3_venv) [niroshen@norn19a nornir_pdb]$ cat config.yaml
inventory:
  plugin: SimpleInventory
  options:
    host_file: "~/nornir_inventory/hosts.yaml"
    group_file: "~/nornir_inventory/groups.yaml"
    defaults_file: "~/nornir_inventory/defaults.yaml"

logging:
  log_file: nornir.out

runner:
  plugin: serial
(py3_venv) [niroshen@norn19a nornir_pdb]$ cat ~/nornir_inventory/hosts.yaml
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
(py3_venv) [niroshen@norn19a nornir_pdb]$ cat config.yaml
inventory:
  plugin: SimpleInventory
  options:
    host_file: "~/nornir_inventory/hosts.yaml"
    group_file: "~/nornir_inventory/groups.yaml"
    defaults_file: "~/nornir_inventory/defaults.yaml"

logging:
  log_file: nornir.out

runner:
  plugin: serial
(py3_venv) [niroshen@norn19a nornir_pdb]$ cat ~/nornir_inventory/groups.yaml
---
ios:
  platform: ios
  connection_options:
    netmiko:
      platform: cisco_ios
      extras: {}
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
        global_delay_factor: 1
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
(py3_venv) [niroshen@norn19a nornir_pdb]$
(py3_venv) [niroshen@norn19a nornir_pdb]$
(py3_venv) [niroshen@norn19a nornir_pdb]$ cat ~/nornir_inventory/defaults.yaml
---
username: pyclass
password: 88newclass
(py3_venv) [niroshen@norn19a nornir_pdb]$
(py3_venv) [niroshen@norn19a nornir_pdb]$
(py3_venv) [niroshen@norn19a nornir_pdb]$ ls
config.yaml  nr_test.py
(py3_venv) [niroshen@norn19a nornir_pdb]$ cat nr_test.py
import pdbr  # noqa
from nornir import InitNornir
from nornir_netmiko import netmiko_send_command


def test_task(task):
    print(task)
    print(task.host)
    results = task.run(task=netmiko_send_command, command_string="show ip int brief")
    print(results)


if __name__ == "__main__":

    # pdbr.set_trace()

    # config.yaml is using the "serial" runner
    nr = InitNornir(config_file="config.yaml")
    results = nr.run(task=test_task)
    print(nr)
(py3_venv) [niroshen@norn19a nornir_pdb]$ vi nr_test.py
(py3_venv) [niroshen@norn19a nornir_pdb]$ cat nr_test.py
import pdbr  # noqa
from nornir import InitNornir
from nornir_netmiko import netmiko_send_command


def test_task(task):
    print(task)
    print(task.host)
    results = task.run(task=netmiko_send_command, command_string="show ip int brief")
    print(results)


if __name__ == "__main__":

    pdbr.set_trace()

    # config.yaml is using the "serial" runner
    nr = InitNornir(config_file="config.yaml")
    results = nr.run(task=test_task)
    print(nr)
(py3_venv) [niroshen@norn19a nornir_pdb]$
(py3_venv) [niroshen@norn19a nornir_pdb]$
(py3_venv) [niroshen@norn19a nornir_pdb]$ python nr_test.py
> /home/niroshen/kirk-nor-notes/class3/nornir_pdb/nr_test.py(18)<module>()
     16
     17     # config.yaml is using the "serial" runner
---> 18     nr = InitNornir(config_file="config.yaml")
     19     results = nr.run(task=test_task)
     20     print(nr)

(Pdbr) help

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

╭────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
│ Visit https://github.com/cansarigol/pdbr for more!                                                                                         │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
(Pdbr) help c
c(ont(inue))
        Continue execution, only stop when a breakpoint is encountered.
(Pdbr) help n
n(ext)
        Continue execution until the next line in the current function
        is reached or it returns.
(Pdbr) help p
p expression
        Print the value of the expression.
(Pdbr) help l
l
            List 11 lines source code for the current file.
(Pdbr) help ll
longlist | ll
            List the whole source code for the current function or frame.
(Pdbr) ll
   1 import pdbr  # noqa
   2 from nornir import InitNornir
   3 from nornir_netmiko import netmiko_send_command
   4
   5
   6 def test_task(task):
   7     print(task)
   8     print(task.host)
   9     results = task.run(task=netmiko_send_command, command_string="show ip int brief")
  10     print(results)
  11
  12
  13 if __name__ == "__main__":
  14
  15     pdbr.set_trace()
  16
  17     # config.yaml is using the "serial" runner
❱ 18     nr = InitNornir(config_file="config.yaml")
  19     results = nr.run(task=test_task)
  20     print(nr)
  21
(Pdbr) l
  13 if __name__ == "__main__":
  14
  15     pdbr.set_trace()
  16
  17     # config.yaml is using the "serial" runner
❱ 18     nr = InitNornir(config_file="config.yaml")
  19     results = nr.run(task=test_task)
  20     print(nr)
  21
(Pdbr) l 1,4
  13 if __name__ == "__main__":
  14
  15     pdbr.set_trace()
  16
  17     # config.yaml is using the "serial" runner
❱ 18     nr = InitNornir(config_file="config.yaml")
  19     results = nr.run(task=test_task)
  20     print(nr)
  21
(Pdbr) list 1,4
      1 import pdbr  # noqa
      2 from nornir import InitNornir
      3 from nornir_netmiko import netmiko_send_command
      4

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

╭────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
│ Visit https://github.com/cansarigol/pdbr for more!                                                                                         │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
(Pdbr) help n
n(ext)
        Continue execution until the next line in the current function
        is reached or it returns.
(Pdbr)
n(ext)
        Continue execution until the next line in the current function
        is reached or it returns.
(Pdbr) dir
<built-in function dir>
(Pdbr) dir()
[
    'InitNornir',
    '__annotations__',
    '__builtins__',
    '__cached__',
    '__doc__',
    '__file__',
    '__loader__',
    '__name__',
    '__package__',
    '__spec__',
    'netmiko_send_command',
    'pdbr',
    'test_task'
]
(Pdbr) n
> /home/niroshen/kirk-nor-notes/class3/nornir_pdb/nr_test.py(19)<module>()
     16
     17     # config.yaml is using the "serial" runner
     18     nr = InitNornir(config_file="config.yaml")
---> 19     results = nr.run(task=test_task)
     20     print(nr)

(Pdbr) dir()
[
    'InitNornir',
    '__annotations__',
    '__builtins__',
    '__cached__',
    '__doc__',
    '__file__',
    '__loader__',
    '__name__',
    '__package__',
    '__spec__',
    'netmiko_send_command',
    'nr',
    'pdbr',
    'test_task'
]
(Pdbr) nr
<nornir.core.Nornir object at 0x7f4af0f6b650>
(Pdbr) nr.inventory.hosts
{
    'cisco3': Host: cisco3,
    'cisco4': Host: cisco4,
    'nxos1': Host: nxos1,
    'nxos2': Host: nxos2,
    'arista1': Host: arista1,
    'arista2': Host: arista2,
    'arista3': Host: arista3,
    'arista4': Host: arista4,
    'srx2': Host: srx2
}
(Pdbr) s
--Call--
> /home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/__init__.py(90)run()
     88         return b
     89
---> 90     def run(
     91         self,
     92         task: Callable[..., Any],

(Pdbr) n
> /home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/__init__.py(117)run()
    115             :obj:`nornir.core.task.AggregatedResult`: results of each execution
    116         """
--> 117         run_task = Task(
    118             task,
    119             self,

(Pdbr) n
> /home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/__init__.py(118)run()
    116         """
    117         run_task = Task(
--> 118             task,
    119             self,
    120             global_dry_run=self.data.dry_run,

(Pdbr) list 1,4
      1 from __future__ import annotations
      2
      3 import logging
      4 from typing import TYPE_CHECKING, Any

(Pdbr) up
> /home/niroshen/kirk-nor-notes/class3/nornir_pdb/nr_test.py(19)<module>()
     16
     17     # config.yaml is using the "serial" runner
     18     nr = InitNornir(config_file="config.yaml")
---> 19     results = nr.run(task=test_task)
     20     print(nr)

(Pdbr) down
> /home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/__init__.py(118)run()
    116         """
    117         run_task = Task(
--> 118             task,
    119             self,
    120             global_dry_run=self.data.dry_run,

(Pdbr) break 6
Breakpoint 1 at /home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/__init__.py:6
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

╭────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
│ Visit https://github.com/cansarigol/pdbr for more!                                                                                         │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
(Pdbr) up
> /home/niroshen/kirk-nor-notes/class3/nornir_pdb/nr_test.py(19)<module>()
     16
     17     # config.yaml is using the "serial" runner
     18     nr = InitNornir(config_file="config.yaml")
---> 19     results = nr.run(task=test_task)
     20     print(nr)

(Pdbr) break 6
Breakpoint 2 at /home/niroshen/kirk-nor-notes/class3/nornir_pdb/nr_test.py:6
(Pdbr) help clear
cl(ear) filename:lineno
cl(ear) [bpnumber ]
        With a space separated list of breakpoint numbers, clear
        those breakpoints.  Without argument, clear all breaks (but
        first ask confirmation).  With a filename:lineno argument,
        clear all breaks at that line in that file.
(Pdbr) clear 1
Deleted breakpoint 1 at /home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/__init__.py:6
(Pdbr) n
test_task
cisco3
MultiResult: [Result: "netmiko_send_command"]
test_task
cisco4
MultiResult: [Result: "netmiko_send_command"]
test_task
nxos1
MultiResult: [Result: "netmiko_send_command"]
test_task
nxos2
MultiResult: [Result: "netmiko_send_command"]
test_task
arista1
MultiResult: [Result: "netmiko_send_command"]
test_task
arista2
MultiResult: [Result: "netmiko_send_command"]
test_task
arista3
MultiResult: [Result: "netmiko_send_command"]
test_task
arista4
MultiResult: [Result: "netmiko_send_command"]
test_task
srx2
> /home/niroshen/kirk-nor-notes/class3/nornir_pdb/nr_test.py(20)<module>()
     16
     17     # config.yaml is using the "serial" runner
     18     nr = InitNornir(config_file="config.yaml")
     19     results = nr.run(task=test_task)
---> 20     print(nr)

(Pdbr) results
AggregatedResult (test_task): {'cisco3': MultiResult: [Result: "test_task", Result: "netmiko_send_command"], 'cisco4': MultiResult: [Result:
"test_task", Result: "netmiko_send_command"], 'nxos1': MultiResult: [Result: "test_task", Result: "netmiko_send_command"], 'nxos2':
MultiResult: [Result: "test_task", Result: "netmiko_send_command"], 'arista1': MultiResult: [Result: "test_task", Result:
"netmiko_send_command"], 'arista2': MultiResult: [Result: "test_task", Result: "netmiko_send_command"], 'arista3': MultiResult: [Result:
"test_task", Result: "netmiko_send_command"], 'arista4': MultiResult: [Result: "test_task", Result: "netmiko_send_command"], 'srx2':
MultiResult: [Result: "test_task", Result: "netmiko_send_command"]}
(Pdbr) dir(results)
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
    'failed',
    'failed_hosts',
    'fromkeys',
    'get',
    'items',
    'keys',
    'name',
    'pop',
    'popitem',
    'raise_on_error',
    'setdefault',
    'update',
    'values'
]
(Pdbr) results.items()
dict_items([('cisco3', MultiResult: [Result: "test_task", Result: "netmiko_send_command"]), ('cisco4', MultiResult: [Result: "test_task",
Result: "netmiko_send_command"]), ('nxos1', MultiResult: [Result: "test_task", Result: "netmiko_send_command"]), ('nxos2', MultiResult:
[Result: "test_task", Result: "netmiko_send_command"]), ('arista1', MultiResult: [Result: "test_task", Result: "netmiko_send_command"]),
('arista2', MultiResult: [Result: "test_task", Result: "netmiko_send_command"]), ('arista3', MultiResult: [Result: "test_task", Result:
"netmiko_send_command"]), ('arista4', MultiResult: [Result: "test_task", Result: "netmiko_send_command"]), ('srx2', MultiResult: [Result:
"test_task", Result: "netmiko_send_command"])])
(Pdbr) results['cisco3]
*** SyntaxError: unterminated string literal (detected at line 1)
(Pdbr) results['cisco3']
MultiResult: [Result: "test_task", Result: "netmiko_send_command"]
(Pdbr) results['cisco3'].items()
*** AttributeError: 'Result' object has no attribute 'items'
(Pdbr) results['cisco3'].result
(Pdbr) dir(results['cisco3'])
[
    '__add__',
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
    '__getattr__',
    '__getattribute__',
    '__getitem__',
    '__getstate__',
    '__gt__',
    '__hash__',
    '__iadd__',
    '__imul__',
    '__init__',
    '__init_subclass__',
    '__iter__',
    '__le__',
    '__len__',
    '__lt__',
    '__module__',
    '__mul__',
    '__ne__',
    '__new__',
    '__orig_bases__',
    '__reduce__',
    '__reduce_ex__',
    '__repr__',
    '__reversed__',
    '__rmul__',
    '__setattr__',
    '__setitem__',
    '__sizeof__',
    '__str__',
    '__subclasshook__',
    '__weakref__',
    'append',
    'changed',
    'clear',
    'copy',
    'count',
    'extend',
    'failed',
    'index',
    'insert',
    'name',
    'pop',
    'raise_on_error',
    'remove',
    'reverse',
    'sort'
]
(Pdbr) results['cisco3'][0]
Result: "test_task"
(Pdbr) dir(results['cisco3'][0])
[
    '__class__',
    '__delattr__',
    '__dict__',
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
    '__lt__',
    '__module__',
    '__ne__',
    '__new__',
    '__reduce__',
    '__reduce_ex__',
    '__repr__',
    '__setattr__',
    '__sizeof__',
    '__str__',
    '__subclasshook__',
    '__weakref__',
    'changed',
    'diff',
    'exception',
    'failed',
    'host',
    'name',
    'result',
    'severity_level',
    'stderr',
    'stdout'
]
(Pdbr) dir(results['cisco3'][0]).result
*** AttributeError: 'list' object has no attribute 'result'
(Pdbr) dir(results['cisco3'][0])result
*** SyntaxError: invalid syntax
(Pdbr) dir(results['cisco3'][0]).result()
*** AttributeError: 'list' object has no attribute 'result'
(Pdbr) dir(results['cisco3'][0]).host
*** AttributeError: 'list' object has no attribute 'host'
(Pdbr) results['cisco3'][0].result
(Pdbr) results['cisco3'][0].name
'test_task'
(Pdbr)
'test_task'
(Pdbr) n
<nornir.core.Nornir object at 0x7f4af0f6b650>
None
> /home/niroshen/kirk-nor-notes/class3/nornir_pdb/nr_test.py(20)<module>()
     16
     17     # config.yaml is using the "serial" runner
     18     nr = InitNornir(config_file="config.yaml")
     19     results = nr.run(task=test_task)
---> 20     print(nr)

(Pdbr) !print(results)
AggregatedResult (test_task): {'cisco3': MultiResult: [Result: "test_task", Result: "netmiko_send_command"], 'cisco4': MultiResult: [Result: "test_task", Result: "netmiko_send_command"], 'nxos1': MultiResult: [Result: "test_task", Result: "netmiko_send_command"], 'nxos2': MultiResult: [Result: "test_task", Result: "netmiko_send_command"], 'arista1': MultiResult: [Result: "test_task", Result: "netmiko_send_command"], 'arista2': MultiResult: [Result: "test_task", Result: "netmiko_send_command"], 'arista3': MultiResult: [Result: "test_task", Result: "netmiko_send_command"], 'arista4': MultiResult: [Result: "test_task", Result: "netmiko_send_command"], 'srx2': MultiResult: [Result: "test_task", Result: "netmiko_send_command"]}
(Pdbr) p results
AggregatedResult (test_task): {'cisco3': MultiResult: [Result: "test_task", Result: "netmiko_send_command"], 'cisco4': MultiResult: [Result:
"test_task", Result: "netmiko_send_command"], 'nxos1': MultiResult: [Result: "test_task", Result: "netmiko_send_command"], 'nxos2':
MultiResult: [Result: "test_task", Result: "netmiko_send_command"], 'arista1': MultiResult: [Result: "test_task", Result:
"netmiko_send_command"], 'arista2': MultiResult: [Result: "test_task", Result: "netmiko_send_command"], 'arista3': MultiResult: [Result:
"test_task", Result: "netmiko_send_command"], 'arista4': MultiResult: [Result: "test_task", Result: "netmiko_send_command"], 'srx2':
MultiResult: [Result: "test_task", Result: "netmiko_send_command"]}
(Pdbr) results[0]
*** KeyError: 0
(Pdbr) dir(results)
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
    'failed',
    'failed_hosts',
    'fromkeys',
    'get',
    'items',
    'keys',
    'name',
    'pop',
    'popitem',
    'raise_on_error',
    'setdefault',
    'update',
    'values'
]
(Pdbr) results.keys()
dict_keys(['cisco3', 'cisco4', 'nxos1', 'nxos2', 'arista1', 'arista2', 'arista3', 'arista4', 'srx2'])
(Pdbr) results['cisco3]
*** SyntaxError: unterminated string literal (detected at line 1)
(Pdbr) results['cisco3']
MultiResult: [Result: "test_task", Result: "netmiko_send_command"]
(Pdbr) results['cisco3'][0]
Result: "test_task"
(Pdbr) dir(results['cisco3'][0])
[
    '__class__',
    '__delattr__',
    '__dict__',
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
    '__lt__',
    '__module__',
    '__ne__',
    '__new__',
    '__reduce__',
    '__reduce_ex__',
    '__repr__',
    '__setattr__',
    '__sizeof__',
    '__str__',
    '__subclasshook__',
    '__weakref__',
    'changed',
    'diff',
    'exception',
    'failed',
    'host',
    'name',
    'result',
    'severity_level',
    'stderr',
    'stdout'
]
(Pdbr) results['cisco3'][0].name
'test_task'
(Pdbr) quit()
Traceback (most recent call last):
  File "/usr/lib64/python3.11/bdb.py", line 94, in trace_dispatch
    return self.dispatch_return(frame, arg)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.11/bdb.py", line 156, in dispatch_return
    if self.quitting: raise BdbQuit
                      ^^^^^^^^^^^^^
bdb.BdbQuit
(py3_venv) [niroshen@norn19a nornir_pdb]$ ls
config.yaml  nornir.out  nr_test.py
(py3_venv) [niroshen@norn19a nornir_pdb]$ python nr_test.py
> /home/niroshen/kirk-nor-notes/class3/nornir_pdb/nr_test.py(18)<module>()
     16
     17     # config.yaml is using the "serial" runner
---> 18     nr = InitNornir(config_file="config.yaml")
     19     results = nr.run(task=test_task)
     20     print(nr)

(Pdbr) n
> /home/niroshen/kirk-nor-notes/class3/nornir_pdb/nr_test.py(19)<module>()
     16
     17     # config.yaml is using the "serial" runner
     18     nr = InitNornir(config_file="config.yaml")
---> 19     results = nr.run(task=test_task)
     20     print(nr)

(Pdbr) n
test_task
cisco3
MultiResult: [Result: "netmiko_send_command"]
test_task
cisco4
MultiResult: [Result: "netmiko_send_command"]
test_task
nxos1
MultiResult: [Result: "netmiko_send_command"]
test_task
nxos2
MultiResult: [Result: "netmiko_send_command"]
test_task
arista1
MultiResult: [Result: "netmiko_send_command"]
test_task
arista2
MultiResult: [Result: "netmiko_send_command"]
test_task
arista3
MultiResult: [Result: "netmiko_send_command"]
test_task
arista4
MultiResult: [Result: "netmiko_send_command"]
test_task
srx2
> /home/niroshen/kirk-nor-notes/class3/nornir_pdb/nr_test.py(20)<module>()
     16
     17     # config.yaml is using the "serial" runner
     18     nr = InitNornir(config_file="config.yaml")
     19     results = nr.run(task=test_task)
---> 20     print(nr)

(Pdbr) results
AggregatedResult (test_task): {'cisco3': MultiResult: [Result: "test_task", Result: "netmiko_send_command"], 'cisco4': MultiResult: [Result:
"test_task", Result: "netmiko_send_command"], 'nxos1': MultiResult: [Result: "test_task", Result: "netmiko_send_command"], 'nxos2':
MultiResult: [Result: "test_task", Result: "netmiko_send_command"], 'arista1': MultiResult: [Result: "test_task", Result:
"netmiko_send_command"], 'arista2': MultiResult: [Result: "test_task", Result: "netmiko_send_command"], 'arista3': MultiResult: [Result:
"test_task", Result: "netmiko_send_command"], 'arista4': MultiResult: [Result: "test_task", Result: "netmiko_send_command"], 'srx2':
MultiResult: [Result: "test_task", Result: "netmiko_send_command"]}
(Pdbr) results['srx']
*** KeyError: 'srx'
(Pdbr) results['srx2']
MultiResult: [Result: "test_task", Result: "netmiko_send_command"]
(Pdbr) dir(results['srx2'])
[
    '__add__',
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
    '__getattr__',
    '__getattribute__',
    '__getitem__',
    '__getstate__',
    '__gt__',
    '__hash__',
    '__iadd__',
    '__imul__',
    '__init__',
    '__init_subclass__',
    '__iter__',
    '__le__',
    '__len__',
    '__lt__',
    '__module__',
    '__mul__',
    '__ne__',
    '__new__',
    '__orig_bases__',
    '__reduce__',
    '__reduce_ex__',
    '__repr__',
    '__reversed__',
    '__rmul__',
    '__setattr__',
    '__setitem__',
    '__sizeof__',
    '__str__',
    '__subclasshook__',
    '__weakref__',
    'append',
    'changed',
    'clear',
    'copy',
    'count',
    'extend',
    'failed',
    'index',
    'insert',
    'name',
    'pop',
    'raise_on_error',
    'remove',
    'reverse',
    'sort'
]
(Pdbr) results['srx2']
MultiResult: [Result: "test_task", Result: "netmiko_send_command"]
(Pdbr) results['srx2'][0]
Result: "test_task"
(Pdbr) results['srx2'][1]
Result: "netmiko_send_command"
(Pdbr) results['srx2'][1].result
'Traceback (most recent call last):\n  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py", line 102, in
start\n    r = self.task(self, **self.params)\n        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File
"/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir_netmiko/tasks/netmiko_send_command.py", line 32, in netmiko_send_command\n
result = net_connect.send_command(command_string, **kwargs)\n             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File
"/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/utilities.py", line 653, in wrapper_decorator\n    return func(self,
*args, **kwargs)\n           ^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File
"/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1776, in send_command\n    new_data =
self.command_echo_read(cmd=cmd, read_timeout=10)\n               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File
"/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1485, in command_echo_read\n    new_data =
self.read_until_pattern(pattern=re.escape(cmd), read_timeout=read_timeout)\n
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File
"/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 750, in read_until_pattern\n    raise
ReadTimeout(msg)\nnetmiko.exceptions.ReadTimeout: \n\nPattern not detected: \'show\\\\ ip\\\\ int\\\\ brief\' in output.\n\nThings you might
try to fix this:\n1. Adjust the regex pattern to better identify the terminating string. Note, in\nmany situations the pattern is
automatically based on the network device\'s prompt.\n2. Increase the read_timeout to a larger value.\n\nYou can also look at the Netmiko
session_log or debug log for more information.\n\n\n'
(Pdbr) results['cisco3'][1].result
'Interface              IP-Address      OK? Method Status                Protocol\nGigabitEthernet0/0/0   10.220.88.22    YES NVRAM  up
up      \nGigabitEthernet0/0/1   unassigned      YES NVRAM  administratively down down    \nGigabitEthernet0/1/0   unassigned      YES unset
down                  down    \nGigabitEthernet0/1/1   unassigned      YES unset  down                  down    \nGigabitEthernet0/1/2
unassigned      YES unset  down                  down    \nGigabitEthernet0/1/3   unassigned      YES unset  down                  down
\nVlan1                  unassigned      YES unset  up                    down    '
(Pdbr) !print(results['cisco3'][1].result)
Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0/0   10.220.88.22    YES NVRAM  up                    up
GigabitEthernet0/0/1   unassigned      YES NVRAM  administratively down down
GigabitEthernet0/1/0   unassigned      YES unset  down                  down
GigabitEthernet0/1/1   unassigned      YES unset  down                  down
GigabitEthernet0/1/2   unassigned      YES unset  down                  down
GigabitEthernet0/1/3   unassigned      YES unset  down                  down
Vlan1                  unassigned      YES unset  up                    down
(Pdbr) list
     15     pdbr.set_trace()
     16
     17     # config.yaml is using the "serial" runner
     18     nr = InitNornir(config_file="config.yaml")
     19     results = nr.run(task=test_task)
---> 20     print(nr)

(Pdbr) !aaa = 'some var'
(Pdbr) aaa
'some var'
(Pdbr) !print(aaa)
some var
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

╭────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
│ Visit https://github.com/cansarigol/pdbr for more!                                                                                         │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
(Pdbr) help diff
diff <expr1> <expr2>
            Semantic diff of two expressions evaluated in the current frame.
(Pdbr)
diff <expr1> <expr2>
            Semantic diff of two expressions evaluated in the current frame.
(Pdbr)
diff <expr1> <expr2>
            Semantic diff of two expressions evaluated in the current frame.
(Pdbr) help pp
pp expression
            Rich pretty print.
(Pdbr) help p
p expression
        Print the value of the expression.
(Pdbr) quit()
Traceback (most recent call last):
  File "/home/niroshen/kirk-nor-notes/class3/nornir_pdb/nr_test.py", line 20, in <module>
    print(nr)
    ^^^^^
  File "/usr/lib64/python3.11/bdb.py", line 90, in trace_dispatch
    return self.dispatch_line(frame)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.11/bdb.py", line 115, in dispatch_line
    if self.quitting: raise BdbQuit
                      ^^^^^^^^^^^^^
bdb.BdbQuit
(py3_venv) [niroshen@norn19a nornir_pdb]$
(py3_venv) [niroshen@norn19a nornir_pdb]$
(py3_venv) [niroshen@norn19a nornir_pdb]$
(py3_venv) [niroshen@norn19a nornir_pdb]$ ls
config.yaml  nornir.out  nr_test.py
(py3_venv) [niroshen@norn19a nornir_pdb]$
(py3_venv) [niroshen@norn19a nornir_pdb]$
(py3_venv) [niroshen@norn19a nornir_pdb]$ vi nr_test.py
(py3_venv) [niroshen@norn19a nornir_pdb]$ python nr_test.py
> /home/niroshen/kirk-nor-notes/class3/nornir_pdb/nr_test.py(18)<module>()
     16
     17     # config.yaml is using the "serial" runner
---> 18     nr = InitNornir(config_file="config.yaml")
     19     results = nr.run(task=test_task, num_workers=1)
     20     print(nr)

(Pdbr) n
> /home/niroshen/kirk-nor-notes/class3/nornir_pdb/nr_test.py(19)<module>()
     16
     17     # config.yaml is using the "serial" runner
     18     nr = InitNornir(config_file="config.yaml")
---> 19     results = nr.run(task=test_task, num_workers=1)
     20     print(nr)

(Pdbr) n
> /home/niroshen/kirk-nor-notes/class3/nornir_pdb/nr_test.py(20)<module>()
     16
     17     # config.yaml is using the "serial" runner
     18     nr = InitNornir(config_file="config.yaml")
     19     results = nr.run(task=test_task, num_workers=1)
---> 20     print(nr)

(Pdbr) n
<nornir.core.Nornir object at 0x7fe5510ba850>
None
> /home/niroshen/kirk-nor-notes/class3/nornir_pdb/nr_test.py(20)<module>()
     16
     17     # config.yaml is using the "serial" runner
     18     nr = InitNornir(config_file="config.yaml")
     19     results = nr.run(task=test_task, num_workers=1)
---> 20     print(nr)

(Pdbr) results
AggregatedResult (test_task): {'cisco3': MultiResult: [Result: "test_task"], 'cisco4': MultiResult: [Result: "test_task"], 'nxos1':
MultiResult: [Result: "test_task"], 'nxos2': MultiResult: [Result: "test_task"], 'arista1': MultiResult: [Result: "test_task"], 'arista2':
MultiResult: [Result: "test_task"], 'arista3': MultiResult: [Result: "test_task"], 'arista4': MultiResult: [Result: "test_task"], 'srx2':
MultiResult: [Result: "test_task"]}
(Pdbr) results['srx2'][1].result
*** IndexError: list index out of range
(Pdbr) results['srx2']
MultiResult: [Result: "test_task"]
(Pdbr) quit()
Traceback (most recent call last):
  File "/usr/lib64/python3.11/bdb.py", line 94, in trace_dispatch
    return self.dispatch_return(frame, arg)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.11/bdb.py", line 156, in dispatch_return
    if self.quitting: raise BdbQuit
                      ^^^^^^^^^^^^^
bdb.BdbQuit
(py3_venv) [niroshen@norn19a nornir_pdb]$ vi nr_test.py
(py3_venv) [niroshen@norn19a nornir_pdb]$
(py3_venv) [niroshen@norn19a nornir_pdb]$
(py3_venv) [niroshen@norn19a nornir_pdb]$ python nr_test.py
> /home/niroshen/kirk-nor-notes/class3/nornir_pdb/nr_test.py(18)<module>()
     16
     17     # config.yaml is using the "serial" runner
---> 18     nr = InitNornir(config_file="config.yaml")
     19     results = nr.run(task=test_task)
     20     print(nr)

(Pdbr) n
> /home/niroshen/kirk-nor-notes/class3/nornir_pdb/nr_test.py(19)<module>()
     16
     17     # config.yaml is using the "serial" runner
     18     nr = InitNornir(config_file="config.yaml")
---> 19     results = nr.run(task=test_task)
     20     print(nr)

(Pdbr) n
test_task
cisco3
MultiResult: [Result: "netmiko_send_command"]
test_task
cisco4
MultiResult: [Result: "netmiko_send_command"]
test_task
nxos1
MultiResult: [Result: "netmiko_send_command"]
test_task
nxos2
MultiResult: [Result: "netmiko_send_command"]
test_task
arista1
MultiResult: [Result: "netmiko_send_command"]
test_task
arista2
MultiResult: [Result: "netmiko_send_command"]
test_task
arista3
MultiResult: [Result: "netmiko_send_command"]
test_task
arista4
MultiResult: [Result: "netmiko_send_command"]
test_task
srx2
> /home/niroshen/kirk-nor-notes/class3/nornir_pdb/nr_test.py(20)<module>()
     16
     17     # config.yaml is using the "serial" runner
     18     nr = InitNornir(config_file="config.yaml")
     19     results = nr.run(task=test_task)
---> 20     print(nr)

(Pdbr) q
Traceback (most recent call last):
  File "/home/niroshen/kirk-nor-notes/class3/nornir_pdb/nr_test.py", line 20, in <module>
    print(nr)
    ^^^^^
  File "/usr/lib64/python3.11/bdb.py", line 90, in trace_dispatch
    return self.dispatch_line(frame)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.11/bdb.py", line 115, in dispatch_line
    if self.quitting: raise BdbQuit
                      ^^^^^^^^^^^^^
bdb.BdbQuit
(py3_venv) [niroshen@norn19a nornir_pdb]$
(py3_venv) [niroshen@norn19a nornir_pdb]$ cd ..
(py3_venv) [niroshen@norn19a class3]$ ls
inventory_filtering  inventory_preference  my_terminal_logs  napalm_getters  netmiko_textfsm  nornir_pdb  resolution_and_preference_extras
(py3_venv) [niroshen@norn19a class3]$
(py3_venv) [niroshen@norn19a class3]$ ls -l my_terminal_logs/
total 52
-rw-r--r--. 1 niroshen niroshen 23548 Sep 13 02:11 02_inventory_resolution.log
-rw-r--r--. 1 niroshen niroshen 13317 Sep 13 20:41 03_inventory_filtering.log
-rw-r--r--. 1 niroshen niroshen  9839 Sep 14 03:01 04_resolution_and_preference_extras.log
(py3_venv) [niroshen@norn19a class3]$ vi my_terminal_logs/04_nornir_pdb.log

