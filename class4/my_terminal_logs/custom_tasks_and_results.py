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

 System information as of Mon 28 Sep 08:34:11 UTC 2026

  System load:  0.0                Processes:              227
  Usage of /:   79.5% of 97.87GB   Users logged in:        0
  Memory usage: 2%                 IPv4 address for ens19: 10.99.1.13
  Swap usage:   0%

 * Canonical Workshop gives developers fast, composable, reproducible, and
   secure developer environments that are perfect for agentic workflows.

   https://ubuntu.com/workshop

Expanded Security Maintenance for Applications is not enabled.

25 updates can be applied immediately.
To see these additional updates run: apt list --upgradable

5 additional security updates can be applied with ESM Apps.
Learn more about enabling ESM Apps service at https://ubuntu.com/esm


*** System restart required ***
Last login: Mon Sep 14 11:54:00 2026 from 172.17.77.36
murugin4@mnct0-luas-vm-101:~$
murugin4@mnct0-luas-vm-101:~$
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
Last login: Sun Sep 27 01:17:08 2026 from 80.177.207.80
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$ ls kirk-nor-notes/
README.md  class1  class2  class3  requirements.txt
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$ cp collateral/class4 kirk-nor-notes/
cp: -r not specified; omitting directory 'collateral/class4'
(py3_venv) [niroshen@norn19a ~]$ ls kirk-nor-notes/
README.md  class1  class2  class3  requirements.txt
(py3_venv) [niroshen@norn19a ~]$ cp -r collateral/class4 kirk-nor-notes/
(py3_venv) [niroshen@norn19a ~]$ ls kirk-nor-notes/
README.md  class1  class2  class3  class4  requirements.txt
(py3_venv) [niroshen@norn19a ~]$ ls kirk-nor-notes/class4
collateral  exercises
(py3_venv) [niroshen@norn19a ~]$ ls kirk-nor-notes/class3
inventory_filtering  inventory_preference  my_terminal_logs  napalm_getters  netmiko_textfsm  nornir_pdb  resolution_and_preference_extras
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$ cd kirk-nor-notes/class4
(py3_venv) [niroshen@norn19a class4]$ cp -r collateral/* .
(py3_venv) [niroshen@norn19a class4]$ ls
collateral  custom_tasks_and_results  exercises  napalm_configure  netmiko_config  netmiko_file_copy
(py3_venv) [niroshen@norn19a class4]$
(py3_venv) [niroshen@norn19a class4]$
(py3_venv) [niroshen@norn19a class4]$ rmdir collateral/
rmdir: failed to remove 'collateral/': Directory not empty
(py3_venv) [niroshen@norn19a class4]$ rmdir -r collateral/
rmdir: invalid option -- 'r'
Try 'rmdir --help' for more information.
(py3_venv) [niroshen@norn19a class4]$ rmdir -r collatera
rmdir: invalid option -- 'r'
Try 'rmdir --help' for more information.
(py3_venv) [niroshen@norn19a class4]$ rmdir -r collateral/
rmdir: invalid option -- 'r'
Try 'rmdir --help' for more information.
(py3_venv) [niroshen@norn19a class4]$ rm -r collateral/
(py3_venv) [niroshen@norn19a class4]$ ls
custom_tasks_and_results  exercises  napalm_configure  netmiko_config  netmiko_file_copy
(py3_venv) [niroshen@norn19a class4]$
(py3_venv) [niroshen@norn19a class4]$
(py3_venv) [niroshen@norn19a class4]$ rm 0r exercises/
rm: cannot remove '0r': No such file or directory
rm: cannot remove 'exercises/': Is a directory
(py3_venv) [niroshen@norn19a class4]$ rm -r exercises/
(py3_venv) [niroshen@norn19a class4]$ ls
custom_tasks_and_results  napalm_configure  netmiko_config  netmiko_file_copy
(py3_venv) [niroshen@norn19a class4]$
(py3_venv) [niroshen@norn19a class4]$
(py3_venv) [niroshen@norn19a class4]$
(py3_venv) [niroshen@norn19a class4]$
(py3_venv) [niroshen@norn19a class4]$ cd custom_tasks_and_results/
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ ls
config.yaml  custom_tasks_p1.py  custom_tasks_p1.txt  custom_tasks_p2.py  custom_tasks_p3.py  custom_tasks_p3.txt  custom_tasks_p4.py  custom_tasks_p4.txt
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ cat config.yaml
inventory:
  plugin: SimpleInventory
  options:
    host_file: "~/nornir_inventory/hosts.yaml"
    group_file: "~/nornir_inventory/groups.yaml"
    defaults_file: "~/nornir_inventory/defaults.yaml"

runner:
  plugin: serial
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ cat ~/nornir_inventory/hosts.yaml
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
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ cat ~/nornir_inventory/groups.yaml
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
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ cat ~/nornir_inventory/defaults.yaml
---
username: pyclass
password: 88newclass
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ ls
config.yaml  custom_tasks_p1.py  custom_tasks_p1.txt  custom_tasks_p2.py  custom_tasks_p3.py  custom_tasks_p3.txt  custom_tasks_p4.py  custom_tasks_p4.txt
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ cat custom_tasks_p1.py
from nornir import InitNornir


def my_task(task):
    # import pdbr
    # pdbr.set_trace()
    print("Hello, World!")


def main():
    nr = InitNornir(
        config_file="config.yaml",
        logging={"enabled": False},
        runner={"plugin": "serial", "options": {}},
    )
    nr.run(task=my_task)


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ python custom_tasks_p1.py
Hello, World!
Hello, World!
Hello, World!
Hello, World!
Hello, World!
Hello, World!
Hello, World!
Hello, World!
Hello, World!
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ vi custom_tasks_p1.py
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ python custom_tasks_p1.py
cisco3
Host 'cisco3': task 'my_task' failed with traceback:
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py", line 102, in start
    r = self.task(self, **self.params)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/kirk-nor-notes/class4/custom_tasks_and_results/custom_tasks_p1.py", line 6, in my_task
    print(task.group)
          ^^^^^^^^^^
AttributeError: 'Task' object has no attribute 'group'

cisco4
Host 'cisco4': task 'my_task' failed with traceback:
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py", line 102, in start
    r = self.task(self, **self.params)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/kirk-nor-notes/class4/custom_tasks_and_results/custom_tasks_p1.py", line 6, in my_task
    print(task.group)
          ^^^^^^^^^^
AttributeError: 'Task' object has no attribute 'group'

nxos1
Host 'nxos1': task 'my_task' failed with traceback:
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py", line 102, in start
    r = self.task(self, **self.params)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/kirk-nor-notes/class4/custom_tasks_and_results/custom_tasks_p1.py", line 6, in my_task
    print(task.group)
          ^^^^^^^^^^
AttributeError: 'Task' object has no attribute 'group'

nxos2
Host 'nxos2': task 'my_task' failed with traceback:
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py", line 102, in start
    r = self.task(self, **self.params)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/kirk-nor-notes/class4/custom_tasks_and_results/custom_tasks_p1.py", line 6, in my_task
    print(task.group)
          ^^^^^^^^^^
AttributeError: 'Task' object has no attribute 'group'

arista1
Host 'arista1': task 'my_task' failed with traceback:
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py", line 102, in start
    r = self.task(self, **self.params)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/kirk-nor-notes/class4/custom_tasks_and_results/custom_tasks_p1.py", line 6, in my_task
    print(task.group)
          ^^^^^^^^^^
AttributeError: 'Task' object has no attribute 'group'

arista2
Host 'arista2': task 'my_task' failed with traceback:
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py", line 102, in start
    r = self.task(self, **self.params)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/kirk-nor-notes/class4/custom_tasks_and_results/custom_tasks_p1.py", line 6, in my_task
    print(task.group)
          ^^^^^^^^^^
AttributeError: 'Task' object has no attribute 'group'

arista3
Host 'arista3': task 'my_task' failed with traceback:
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py", line 102, in start
    r = self.task(self, **self.params)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/kirk-nor-notes/class4/custom_tasks_and_results/custom_tasks_p1.py", line 6, in my_task
    print(task.group)
          ^^^^^^^^^^
AttributeError: 'Task' object has no attribute 'group'

arista4
Host 'arista4': task 'my_task' failed with traceback:
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py", line 102, in start
    r = self.task(self, **self.params)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/kirk-nor-notes/class4/custom_tasks_and_results/custom_tasks_p1.py", line 6, in my_task
    print(task.group)
          ^^^^^^^^^^
AttributeError: 'Task' object has no attribute 'group'

srx2
Host 'srx2': task 'my_task' failed with traceback:
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py", line 102, in start
    r = self.task(self, **self.params)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/kirk-nor-notes/class4/custom_tasks_and_results/custom_tasks_p1.py", line 6, in my_task
    print(task.group)
          ^^^^^^^^^^
AttributeError: 'Task' object has no attribute 'group'

(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ vi custom_tasks_p1.py
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ python custom_tasks_p1.py
cisco3
Hello, World!
cisco4
Hello, World!
nxos1
Hello, World!
nxos2
Hello, World!
arista1
Hello, World!
arista2
Hello, World!
arista3
Hello, World!
arista4
Hello, World!
srx2
Hello, World!
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ vi custom_tasks_p1.py
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ cat custom_tasks_p1.py
from nornir import InitNornir


def my_task(task):
    print(task.host)
    #print(task.group)
    # import pdbr
    # pdbr.set_trace()
    print("Hello, World!")


def main():
    nr = InitNornir(
        config_file="config.yaml",
        logging={"enabled": False},
        runner={"plugin": "serial", "options": {}},
    )
    nr = nr.filter(name="arista1")
    nr.run(task=my_task)


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ python custom_tasks_p1.py
arista1
Hello, World!
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ vi custom_tasks_p1.py
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ cat custom_tasks_p1.py
from nornir import InitNornir


def my_task(task):
    print(task.host)
    #print(task.group)
    import pdbr
    pdbr.set_trace()
    print("Hello, World!")


def main():
    nr = InitNornir(
        config_file="config.yaml",
        logging={"enabled": False},
        runner={"plugin": "serial", "options": {}},
    )
    nr = nr.filter(name="arista1")
    nr.run(task=my_task)


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ python custom_tasks_p1.py
arista1
> /home/niroshen/kirk-nor-notes/class4/custom_tasks_and_results/custom_tasks_p1.py(9)my_task()
      7     import pdbr
      8     pdbr.set_trace()
----> 9     print("Hello, World!")
     10
     11

(Pdbr) li
*** NameError: name 'li' is not defined
(Pdbr) l
   4 def my_task(task):
   5     print(task.host)
   6     #print(task.group)
   7     import pdbr
   8     pdbr.set_trace()
❱  9     print("Hello, World!")
  10
  11
  12 def main():
  13     nr = InitNornir(
  14         config_file="config.yaml",
(Pdbr) dir
<built-in function dir>
(Pdbr) dir()
['pdbr', 'task']
(Pdbr) dir(task)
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
    'copy',
    'global_dry_run',
    'host',
    'is_dry_run',
    'name',
    'nornir',
    'params',
    'parent_task',
    'processors',
    'results',
    'run',
    'severity_level',
    'start',
    'task'
]
(Pdbr) print(task.name)
my_task
(Pdbr)
my_task
(Pdbr)
my_task
(Pdbr)
my_task
(Pdbr)
my_task
(Pdbr) dir(task.host)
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
(Pdbr) task.host.hostname
'arista1.lasthop.io'
(Pdbr) task.host.values
<bound method Host.values of Host: arista1>
(Pdbr) task.host.values90
*** AttributeError: 'Host' object has no attribute 'values90'
(Pdbr) task.host.values()
dict_values([])
(Pdbr) task.host.items()
dict_items([])
(Pdbr) task.host.groups
[Group: eos]
(Pdbr) task.host.groups[0]
Group: eos
(Pdbr) task.host.groups[0].name
'eos'
(Pdbr) q
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ vi custom_tasks_p1.py
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ python custom_tasks_p1.py "niro"
Host 'arista1': task 'my_task' failed with traceback:
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py", line 102, in start
    r = self.task(self, **self.params)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: my_task() missing 1 required positional argument: 'my_str'

(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ python custom_tasks_p1.py my_str="niro"
Host 'arista1': task 'my_task' failed with traceback:
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py", line 102, in start
    r = self.task(self, **self.params)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: my_task() missing 1 required positional argument: 'my_str'

(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ vi custom_tasks_p1.py
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ cat custom_tasks_p1.
cat: custom_tasks_p1.: No such file or directory
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ cat custom_tasks_p1.py
from nornir import InitNornir


def my_task(task, my_str):
    print(task.host)
    #print(task.group)
    #import pdbr
    #pdbr.set_trace()
    print(f"{my_str} Hello, World!")


def main():
    nr = InitNornir(
        config_file="config.yaml",
        logging={"enabled": False},
        runner={"plugin": "serial", "options": {}},
    )
    nr = nr.filter(name="arista1")
    nr.run(task=my_task, my_str="Hey")


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ python custom_tasks_p1.py
arista1
Hey Hello, World!
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ cat custom_tasks_p2.py
from nornir import InitNornir
from nornir_utils.plugins.functions import print_result
from nornir_netmiko import netmiko_send_command


def my_task(task):
    if task.host.groups[0].name == "ios":
        cmd = "show run"
        task.run(task=netmiko_send_command, command_string=cmd)
    elif task.host.groups[0].name == "junos":
        cmd = "show configuration"
        task.run(task=netmiko_send_command, command_string=cmd)


def main():
    nr = InitNornir(config_file="config.yaml", logging={"enabled": False})
    result = nr.run(task=my_task)
    print_result(result)


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ vi custom_tasks_p2.py
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ cat custom_tasks_p2.py
from nornir import InitNornir
from nornir_utils.plugins.functions import print_result
from nornir_netmiko import netmiko_send_command


def my_task(task):
    if task.host.groups[0].name == "ios":
        cmd = "show run | inc hostname"
        task.run(task=netmiko_send_command, command_string=cmd)
    elif task.host.groups[0].name == "junos":
        cmd = "show configuration | match hostname"
        task.run(task=netmiko_send_command, command_string=cmd)


def main():
    nr = InitNornir(config_file="config.yaml", logging={"enabled": False})
    result = nr.run(task=my_task)
    print_result(result)


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ python custom_tasks_p2.py
my_task*************************************************************************
* arista1 ** changed : False ***************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* arista2 ** changed : False ***************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* arista3 ** changed : False ***************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* arista4 ** changed : False ***************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* cisco3 ** changed : False ****************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
---- netmiko_send_command ** changed : False ----------------------------------- INFO
hostname cisco3
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* cisco4 ** changed : False ****************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
---- netmiko_send_command ** changed : False ----------------------------------- INFO
hostname cisco4
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* nxos1 ** changed : False *****************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* nxos2 ** changed : False *****************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* srx2 ** changed : False ******************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
---- netmiko_send_command ** changed : False ----------------------------------- INFO
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ vi custom_tasks_p2.py
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ python custom_tasks_p2.py
my_task*************************************************************************
* arista1 ** changed : False ***************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* arista2 ** changed : False ***************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* arista3 ** changed : False ***************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* arista4 ** changed : False ***************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* cisco3 ** changed : False ****************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
---- netmiko_send_command ** changed : False ----------------------------------- INFO
hostname cisco3
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* cisco4 ** changed : False ****************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
---- netmiko_send_command ** changed : False ----------------------------------- INFO
hostname cisco4
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* nxos1 ** changed : False *****************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* nxos2 ** changed : False *****************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* srx2 ** changed : False ******************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
---- netmiko_send_command ** changed : False ----------------------------------- INFO
    host-name srx2;

^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ cat custom_tasks_p2.py
from nornir import InitNornir
from nornir_utils.plugins.functions import print_result
from nornir_netmiko import netmiko_send_command


def my_task(task):
    if task.host.groups[0].name == "ios":
        cmd = "show run | inc hostname"
        task.run(task=netmiko_send_command, command_string=cmd)
    elif task.host.groups[0].name == "junos":
        cmd = "show configuration | match host-name"
        task.run(task=netmiko_send_command, command_string=cmd)


def main():
    nr = InitNornir(config_file="config.yaml", logging={"enabled": False})
    result = nr.run(task=my_task)
    print_result(result)


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ cat custom_tasks_p3.py
from nornir import InitNornir
from nornir.core.task import Result
from nornir_utils.plugins.functions import print_result
from nornir_netmiko import netmiko_send_command


def my_task(task):
    if task.host.groups[0] == "ios":
        cmd = "show run"
        task.run(task=netmiko_send_command, command_string=cmd)
    elif task.host.groups[0] == "junos":
        cmd = "show configuration"
        task.run(task=netmiko_send_command, command_string=cmd)


def new_task(task):
    result = "this task succeeded"
    return Result(host=task.host, result=result, failed=False, changed=True)


def main():
    nr = InitNornir(config_file="config.yaml", logging={"enabled": False})
    # result = nr.run(task=my_task)
    # print_result(result)
    nr = nr.filter(name="arista1")
    result = nr.run(task=new_task)

    # import pdbr
    # pdbr.set_trace()
    print_result(result)


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ vi custom_tasks_p3.py
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ cat custom_tasks_p3.py
from nornir import InitNornir
from nornir.core.task import Result
from nornir_utils.plugins.functions import print_result
from nornir_netmiko import netmiko_send_command


def my_task(task):
    if task.host.groups[0] == "ios":
        cmd = "show run"
        task.run(task=netmiko_send_command, command_string=cmd)
    elif task.host.groups[0] == "junos":
        cmd = "show configuration"
        task.run(task=netmiko_send_command, command_string=cmd)


def new_task(task):
    result = "this task succeeded"
    return Result(host=task.host, result=result, failed=False, changed=True)


def main():
    nr = InitNornir(config_file="config.yaml", logging={"enabled": False})
    # result = nr.run(task=my_task)
    # print_result(result)
    nr = nr.filter(name="arista1")
    result = nr.run(task=new_task)

    import pdbr
    pdbr.set_trace()
    print_result(result)


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ python custom_tasks_p3.py
> /home/niroshen/kirk-nor-notes/class4/custom_tasks_and_results/custom_tasks_p3.py(30)main()
     28     import pdbr
     29     pdbr.set_trace()
---> 30     print_result(result)
     31
     32

(Pdbr) l
  25     nr = nr.filter(name="arista1")
  26     result = nr.run(task=new_task)
  27
  28     import pdbr
  29     pdbr.set_trace()
❱ 30     print_result(result)
  31
  32
  33 if __name__ == "__main__":
  34     main()
  35
(Pdbr) dir()
['nr', 'pdbr', 'result']
(Pdbr) result
AggregatedResult (new_task): {'arista1': MultiResult: [Result: "new_task"]}
(Pdbr) result['arista1']
MultiResult: [Result: "new_task"]
(Pdbr)
MultiResult: [Result: "new_task"]
(Pdbr)
MultiResult: [Result: "new_task"]
(Pdbr) result['arista1'][0]
Result: "new_task"
(Pdbr) dir(result['arista1'][0])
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
(Pdbr) result['arista1'][0].result
'this task succeeded'
(Pdbr) l
  25     nr = nr.filter(name="arista1")
  26     result = nr.run(task=new_task)
  27
  28     import pdbr
  29     pdbr.set_trace()
❱ 30     print_result(result)
  31
  32
  33 if __name__ == "__main__":
  34     main()
  35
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

╭─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
│ Visit https://github.com/cansarigol/pdbr for more!                                                                                                                                  │
╰─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
(Pdbr) list
     25     nr = nr.filter(name="arista1")
     26     result = nr.run(task=new_task)
     27
     28     import pdbr
     29     pdbr.set_trace()
---> 30     print_result(result)
     31
     32
     33 if __name__ == "__main__":
     34     main()

(Pdbr) list 50

(Pdbr) display
Currently displaying:
(Pdbr) help l
l
            List 11 lines source code for the current file.
(Pdbr) l 22
  25     nr = nr.filter(name="arista1")
  26     result = nr.run(task=new_task)
  27
  28     import pdbr
  29     pdbr.set_trace()
❱ 30     print_result(result)
  31
  32
  33 if __name__ == "__main__":
  34     main()
  35
(Pdbr) l 50
  25     nr = nr.filter(name="arista1")
  26     result = nr.run(task=new_task)
  27
  28     import pdbr
  29     pdbr.set_trace()
❱ 30     print_result(result)
  31
  32
  33 if __name__ == "__main__":
  34     main()
  35
(Pdbr) help list
Print lines of code from the current stack frame
(Pdbr) list 50

(Pdbr) list

(Pdbr) list 4
      1 from nornir import InitNornir
      2 from nornir.core.task import Result
      3 from nornir_utils.plugins.functions import print_result
      4 from nornir_netmiko import netmiko_send_command
      5
      6
      7 def my_task(task):
      8     if task.host.groups[0] == "ios":
      9         cmd = "show run"
     10         task.run(task=netmiko_send_command, command_string=cmd)
     11     elif task.host.groups[0] == "junos":

(Pdbr)
     12         cmd = "show configuration"
     13         task.run(task=netmiko_send_command, command_string=cmd)
     14
     15
     16 def new_task(task):
     17     result = "this task succeeded"
     18     return Result(host=task.host, result=result, failed=False, changed=True)
     19
     20
     21 def main():
     22     nr = InitNornir(config_file="config.yaml", logging={"enabled": False})

(Pdbr) result['arista1'][0].changed
True
(Pdbr) result['arista1'][0].failed
False
(Pdbr) q
Traceback (most recent call last):
  File "/home/niroshen/kirk-nor-notes/class4/custom_tasks_and_results/custom_tasks_p3.py", line 34, in <module>
    main()
  File "/home/niroshen/kirk-nor-notes/class4/custom_tasks_and_results/custom_tasks_p3.py", line 30, in main
    print_result(result)
    ^^^^^^^^^^^^
  File "/usr/lib64/python3.11/bdb.py", line 90, in trace_dispatch
    return self.dispatch_line(frame)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.11/bdb.py", line 115, in dispatch_line
    if self.quitting: raise BdbQuit
                      ^^^^^^^^^^^^^
bdb.BdbQuit
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ cat custom_tasks_p4.py
from nornir import InitNornir
from nornir.core.task import Result
from nornir_utils.plugins.functions import print_result
from nornir_netmiko import netmiko_send_command


def my_task(task):
    changed = False
    if task.host.groups[0].name == "ios":
        cmd = "show run | i hostname"
        task.run(task=netmiko_send_command, command_string=cmd)
        changed = True
    elif task.host.groups[0].name == "junos":
        cmd = "show configuration system host-name "
        task.run(task=netmiko_send_command, command_string=cmd)
        changed = True
    return Result(host=task.host, changed=changed, failed=False, result="ran command")


def main():
    nr = InitNornir(
        config_file="config.yaml",
        logging={"enabled": False},
        runner={"plugin": "threaded", "options": {"num_workers": 15}},
    )
    nr = nr.filter(name="srx2")
    result = nr.run(task=my_task)
    print_result(result)

    # import pdbr
    # pdbr.set_trace()


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ vi custom_tasks_p4.py
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ cat custom_tasks_p4.py
from nornir import InitNornir
from nornir.core.task import Result
from nornir_utils.plugins.functions import print_result
from nornir_netmiko import netmiko_send_command


def my_task(task):
    changed = False
    if task.host.groups[0].name == "ios":
        cmd = "show run | i hostname"
        task.run(task=netmiko_send_command, command_string=cmd)
        changed = True
    elif task.host.groups[0].name == "junos":
        cmd = "show configuration system host-name "
        task.run(task=netmiko_send_command, command_string=cmd)
        changed = True
    import pdbr
    pdbr.set_trace()
    return Result(host=task.host, changed=changed, failed=False, result="ran command")


def main():
    nr = InitNornir(
        config_file="config.yaml",
        logging={"enabled": False},
        runner={"plugin": "threaded", "options": {"num_workers": 15}},
    )
    nr = nr.filter(name="srx2")
    result = nr.run(task=my_task)
    print_result(result)

    # import pdbr
    # pdbr.set_trace()


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ python custom_tasks_p4.py
> /home/niroshen/kirk-nor-notes/class4/custom_tasks_and_results/custom_tasks_p4.py(19)my_task()
     17     import pdbr
     18     pdbr.set_trace()
---> 19     return Result(host=task.host, changed=changed, failed=False, result="ran command")
     20
     21

(Pdbr) dir
<built-in function dir>
(Pdbr) dir()
['changed', 'cmd', 'pdbr', 'task']
(Pdbr) n
Result: "None"
> /home/niroshen/kirk-nor-notes/class4/custom_tasks_and_results/custom_tasks_p4.py(19)my_task()
     17     import pdbr
     18     pdbr.set_trace()
---> 19     return Result(host=task.host, changed=changed, failed=False, result="ran command")
     20
     21

(Pdbr) n
> /home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py(103)start()
    101             logger.debug("Host %r: running task %r", self.host.name, self.name)
    102             r = self.task(self, **self.params)
--> 103             if not isinstance(r, Result):
    104                 r = Result(host=host, result=r)
    105

(Pdbr) n
> /home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py(126)start()
    124             r = Result(host, exception=e, result=tb, failed=True)
    125
--> 126         r.name = self.name
    127
    128         if r.severity_level == DEFAULT_SEVERITY_LEVEL:

(Pdbr) n
> /home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py(128)start()
    126         r.name = self.name
    127
--> 128         if r.severity_level == DEFAULT_SEVERITY_LEVEL:
    129             if r.failed:
    130                 r.severity_level = logging.ERROR

(Pdbr) n
> /home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py(129)start()
    127
    128         if r.severity_level == DEFAULT_SEVERITY_LEVEL:
--> 129             if r.failed:
    130                 r.severity_level = logging.ERROR
    131             else:

(Pdbr) n
> /home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py(132)start()
    130                 r.severity_level = logging.ERROR
    131             else:
--> 132                 r.severity_level = self.severity_level
    133
    134         self.results.insert(0, r)

(Pdbr) n
> /home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py(134)start()
    132                 r.severity_level = self.severity_level
    133
--> 134         self.results.insert(0, r)
    135
    136         if self.parent_task is not None:

(Pdbr) n
> /home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py(136)start()
    134         self.results.insert(0, r)
    135
--> 136         if self.parent_task is not None:
    137             self.processors.subtask_instance_completed(self, host, self.results)
    138         else:

(Pdbr) n
> /home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py(139)start()
    137             self.processors.subtask_instance_completed(self, host, self.results)
    138         else:
--> 139             self.processors.task_instance_completed(self, host, self.results)
    140         return self.results
    141

(Pdbr) n
> /home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py(140)start()
    138         else:
    139             self.processors.task_instance_completed(self, host, self.results)
--> 140         return self.results
    141
    142     def run(self, task: Callable[..., Any], **kwargs: Any) -> MultiResult:

(Pdbr) n
MultiResult: ...send_command"]
> /home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py(140)start()
    138         else:
    139             self.processors.task_instance_completed(self, host, self.results)
--> 140         return self.results
    141
    142     def run(self, task: Callable[..., Any], **kwargs: Any) -> MultiResult:

(Pdbr) n
> /usr/lib64/python3.11/concurrent/futures/thread.py(64)run()
     62             self = None
     63         else:
---> 64             self.future.set_result(result)
     65
     66     __class_getitem__ = classmethod(types.GenericAlias)

(Pdbr) n
None
> /usr/lib64/python3.11/concurrent/futures/thread.py(64)run()
     62             self = None
     63         else:
---> 64             self.future.set_result(result)
     65
     66     __class_getitem__ = classmethod(types.GenericAlias)

(Pdbr) n
> /usr/lib64/python3.11/concurrent/futures/thread.py(85)_worker()
     83                 work_item.run()
     84                 # Delete references to object. See issue16284
---> 85                 del work_item
     86
     87                 # attempt to increment idle count

(Pdbr) n
> /usr/lib64/python3.11/concurrent/futures/thread.py(88)_worker()
     86
     87                 # attempt to increment idle count
---> 88                 executor = executor_reference()
     89                 if executor is not None:
     90                     executor._idle_semaphore.release()

(Pdbr) n
> /usr/lib64/python3.11/concurrent/futures/thread.py(89)_worker()
     87                 # attempt to increment idle count
     88                 executor = executor_reference()
---> 89                 if executor is not None:
     90                     executor._idle_semaphore.release()
     91                 del executor

(Pdbr) n
> /usr/lib64/python3.11/concurrent/futures/thread.py(90)_worker()
     88                 executor = executor_reference()
     89                 if executor is not None:
---> 90                     executor._idle_semaphore.release()
     91                 del executor
     92                 continue

(Pdbr) n
> /usr/lib64/python3.11/concurrent/futures/thread.py(91)_worker()
     89                 if executor is not None:
     90                     executor._idle_semaphore.release()
---> 91                 del executor
     92                 continue
     93

(Pdbr) n
> /usr/lib64/python3.11/concurrent/futures/thread.py(92)_worker()
     90                     executor._idle_semaphore.release()
     91                 del executor
---> 92                 continue
     93
     94             executor = executor_reference()

(Pdbr) n
> /usr/lib64/python3.11/concurrent/futures/thread.py(80)_worker()
     78             return
     79     try:
---> 80         while True:
     81             work_item = work_queue.get(block=True)
     82             if work_item is not None:

(Pdbr) q
my_task*************************************************************************
* srx2 ** changed : True *******************************************************
vvvv my_task ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
ran command
---- netmiko_send_command ** changed : False ----------------------------------- INFO
host-name srx2;

^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Exception ignored in atexit callback: <bound method InteractiveShell.atexit_operations of <IPython.terminal.interactiveshell.TerminalInteractiveShell object at 0x7f5de81c1b50>>
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/IPython/core/interactiveshell.py", line 3807, in atexit_operations
    self.history_manager.end_session()
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/IPython/core/history.py", line 574, in end_session
    self.writeout_cache()
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/decorator/__init__.py", line 247, in fun
    return caller(func, *(extras + args), **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/IPython/core/history.py", line 58, in needs_sqlite
    return f(self, *a, **kw)
           ^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/IPython/core/history.py", line 780, in writeout_cache
    self._writeout_input_cache(conn)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/IPython/core/history.py", line 761, in _writeout_input_cache
    with conn:
sqlite3.ProgrammingError: SQLite objects created in a thread can only be used in that same thread. The object was created in thread id 140040663463488 and this is thread id 140041785449984.
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ vi custom_tasks_p4.py
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ python custom_tasks_p4.py
my_task*************************************************************************
* srx2 ** changed : True *******************************************************
vvvv my_task ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
ran command
---- netmiko_send_command ** changed : False ----------------------------------- INFO
host-name srx2;

^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
None
> /home/niroshen/kirk-nor-notes/class4/custom_tasks_and_results/custom_tasks_p4.py(33)main()
     31
     32     import pdbr
---> 33     pdbr.set_trace()
     34
     35

(Pdbr) dir()
['__return__', 'nr', 'pdbr', 'result']
(Pdbr) result
AggregatedResult (my_task): {'srx2': MultiResult: [Result: "my_task", Result: "netmiko_send_command"]}
(Pdbr) result['srx']
*** KeyError: 'srx'
(Pdbr) result['srx2']
MultiResult: [Result: "my_task", Result: "netmiko_send_command"]
(Pdbr)
MultiResult: [Result: "my_task", Result: "netmiko_send_command"]
(Pdbr)
MultiResult: [Result: "my_task", Result: "netmiko_send_command"]
(Pdbr)
MultiResult: [Result: "my_task", Result: "netmiko_send_command"]
(Pdbr)
MultiResult: [Result: "my_task", Result: "netmiko_send_command"]
(Pdbr) q
Traceback (most recent call last):
  File "/home/niroshen/kirk-nor-notes/class4/custom_tasks_and_results/custom_tasks_p4.py", line 37, in <module>
    main()
  File "/usr/lib64/python3.11/bdb.py", line 94, in trace_dispatch
    return self.dispatch_return(frame, arg)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.11/bdb.py", line 156, in dispatch_return
    if self.quitting: raise BdbQuit
                      ^^^^^^^^^^^^^
bdb.BdbQuit
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ vi custom_tasks_p4.py
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ python custom_tasks_p4.py
my_task*************************************************************************
* srx2 ** changed : False ******************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv ERROR
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py", line 102, in start
    r = self.task(self, **self.params)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/kirk-nor-notes/class4/custom_tasks_and_results/custom_tasks_p4.py", line 19, in my_task
    ipdbr.set_trace()
    ^^^^^
NameError: name 'ipdbr' is not defined

---- netmiko_send_command ** changed : False ----------------------------------- INFO
host-name srx2;

^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ vi custom_tasks_p4.py
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ python custom_tasks_p4.py
> /home/niroshen/kirk-nor-notes/class4/custom_tasks_and_results/custom_tasks_p4.py(20)my_task()
     18         import pdbr
     19         pdbr.set_trace()
---> 20     return Result(host=task.host, changed=changed, failed=False, result="ran command")
     21
     22

(Pdbr) q
my_task*************************************************************************
* srx2 ** changed : False ******************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv ERROR
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py", line 102, in start
    r = self.task(self, **self.params)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/kirk-nor-notes/class4/custom_tasks_and_results/custom_tasks_p4.py", line 20, in my_task
    return Result(host=task.host, changed=changed, failed=False, result="ran command")
           ^^^^^^
  File "/usr/lib64/python3.11/bdb.py", line 90, in trace_dispatch
    return self.dispatch_line(frame)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.11/bdb.py", line 115, in dispatch_line
    if self.quitting: raise BdbQuit
                      ^^^^^^^^^^^^^
bdb.BdbQuit

---- netmiko_send_command ** changed : False ----------------------------------- INFO
host-name srx2;

^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Exception ignored in atexit callback: <bound method InteractiveShell.atexit_operations of <IPython.terminal.interactiveshell.TerminalInteractiveShell object at 0x7f2bb79b5b10>>
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/IPython/core/interactiveshell.py", line 3807, in atexit_operations
    self.history_manager.end_session()
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/IPython/core/history.py", line 574, in end_session
    self.writeout_cache()
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/decorator/__init__.py", line 247, in fun
    return caller(func, *(extras + args), **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/IPython/core/history.py", line 58, in needs_sqlite
    return f(self, *a, **kw)
           ^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/IPython/core/history.py", line 780, in writeout_cache
    self._writeout_input_cache(conn)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/IPython/core/history.py", line 761, in _writeout_input_cache
    with conn:
sqlite3.ProgrammingError: SQLite objects created in a thread can only be used in that same thread. The object was created in thread id 139825105598016 and this is thread id 139826227944960.
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ cat custom_tasks_p4.py
from nornir import InitNornir
from nornir.core.task import Result
from nornir_utils.plugins.functions import print_result
from nornir_netmiko import netmiko_send_command


def my_task(task):
    changed = False
    if task.host.groups[0].name == "ios":
        cmd = "show run | i hostname"
        task.run(task=netmiko_send_command, command_string=cmd)
        changed = True
    elif task.host.groups[0].name == "junos":
        cmd = "show configuration system host-name "
        task.run(task=netmiko_send_command, command_string=cmd)
        changed = True

        import pdbr
        pdbr.set_trace()
    return Result(host=task.host, changed=changed, failed=False, result="ran command")


def main():
    nr = InitNornir(
        config_file="config.yaml",
        logging={"enabled": False},
        runner={"plugin": "threaded", "options": {"num_workers": 15}},
    )
    nr = nr.filter(name="srx2")
    result = nr.run(task=my_task)
    print_result(result)

    #import pdbr
    #pdbr.set_trace()


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ python custom_tasks_p4.py
> /home/niroshen/kirk-nor-notes/class4/custom_tasks_and_results/custom_tasks_p4.py(20)my_task()
     18         import pdbr
     19         pdbr.set_trace()
---> 20     return Result(host=task.host, changed=changed, failed=False, result="ran command")
     21
     22

(Pdbr) dir()
['changed', 'cmd', 'pdbr', 'task']
(Pdbr) q
my_task*************************************************************************
* srx2 ** changed : False ******************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv ERROR
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py", line 102, in start
    r = self.task(self, **self.params)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/kirk-nor-notes/class4/custom_tasks_and_results/custom_tasks_p4.py", line 20, in my_task
    return Result(host=task.host, changed=changed, failed=False, result="ran command")
           ^^^^^^
  File "/usr/lib64/python3.11/bdb.py", line 90, in trace_dispatch
    return self.dispatch_line(frame)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.11/bdb.py", line 115, in dispatch_line
    if self.quitting: raise BdbQuit
                      ^^^^^^^^^^^^^
bdb.BdbQuit

---- netmiko_send_command ** changed : False ----------------------------------- INFO
host-name srx2;

^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Exception ignored in atexit callback: <bound method InteractiveShell.atexit_operations of <IPython.terminal.interactiveshell.TerminalInteractiveShell object at 0x7f67ebdb5d10>>
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/IPython/core/interactiveshell.py", line 3807, in atexit_operations
    self.history_manager.end_session()
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/IPython/core/history.py", line 574, in end_session
    self.writeout_cache()
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/decorator/__init__.py", line 247, in fun
    return caller(func, *(extras + args), **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/IPython/core/history.py", line 58, in needs_sqlite
    return f(self, *a, **kw)
           ^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/IPython/core/history.py", line 780, in writeout_cache
    self._writeout_input_cache(conn)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/IPython/core/history.py", line 761, in _writeout_input_cache
    with conn:
sqlite3.ProgrammingError: SQLite objects created in a thread can only be used in that same thread. The object was created in thread id 140083676051008 and this is thread id 140084798995968.
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ cat custom_tasks_p4.py
from nornir import InitNornir
from nornir.core.task import Result
from nornir_utils.plugins.functions import print_result
from nornir_netmiko import netmiko_send_command


def my_task(task):
    changed = False
    if task.host.groups[0].name == "ios":
        cmd = "show run | i hostname"
        task.run(task=netmiko_send_command, command_string=cmd)
        changed = True
    elif task.host.groups[0].name == "junos":
        cmd = "show configuration system host-name "
        task.run(task=netmiko_send_command, command_string=cmd)
        changed = True

        import pdbr
        pdbr.set_trace()
    return Result(host=task.host, changed=changed, failed=False, result="ran command")


def main():
    nr = InitNornir(
        config_file="config.yaml",
        logging={"enabled": False},
        runner={"plugin": "threaded", "options": {"num_workers": 15}},
    )
    nr = nr.filter(name="srx2")
    result = nr.run(task=my_task)
    print_result(result)

    #import pdbr
    #pdbr.set_trace()


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ vi custom_tasks_p4.py
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ cat custom_tasks_p4.py
from nornir import InitNornir
from nornir.core.task import Result
from nornir_utils.plugins.functions import print_result
from nornir_netmiko import netmiko_send_command


def my_task(task):
    changed = False
    if task.host.groups[0].name == "ios":
        cmd = "show run | i hostname"
        task.run(task=netmiko_send_command, command_string=cmd)
        changed = True
    elif task.host.groups[0].name == "junos":
        cmd = "show configuration system host-name "
        result = task.run(task=netmiko_send_command, command_string=cmd)
        changed = True

        import pdbr
        pdbr.set_trace()
    return Result(host=task.host, changed=changed, failed=False, result="ran command")


def main():
    nr = InitNornir(
        config_file="config.yaml",
        logging={"enabled": False},
        runner={"plugin": "threaded", "options": {"num_workers": 15}},
    )
    nr = nr.filter(name="srx2")
    result = nr.run(task=my_task)
    print_result(result)

    #import pdbr
    #pdbr.set_trace()


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ python custom_tasks_p4.py
> /home/niroshen/kirk-nor-notes/class4/custom_tasks_and_results/custom_tasks_p4.py(20)my_task()
     18         import pdbr
     19         pdbr.set_trace()
---> 20     return Result(host=task.host, changed=changed, failed=False, result="ran command")
     21
     22

(Pdbr) dir()
['changed', 'cmd', 'pdbr', 'result', 'task']
(Pdbr) result
MultiResult: [Result: "netmiko_send_command"]
(Pdbr) q
my_task*************************************************************************
* srx2 ** changed : False ******************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv ERROR
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py", line 102, in start
    r = self.task(self, **self.params)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/kirk-nor-notes/class4/custom_tasks_and_results/custom_tasks_p4.py", line 20, in my_task
    return Result(host=task.host, changed=changed, failed=False, result="ran command")
           ^^^^^^
  File "/usr/lib64/python3.11/bdb.py", line 90, in trace_dispatch
    return self.dispatch_line(frame)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.11/bdb.py", line 115, in dispatch_line
    if self.quitting: raise BdbQuit
                      ^^^^^^^^^^^^^
bdb.BdbQuit

---- netmiko_send_command ** changed : False ----------------------------------- INFO
host-name srx2;

^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Exception ignored in atexit callback: <bound method InteractiveShell.atexit_operations of <IPython.terminal.interactiveshell.TerminalInteractiveShell object at 0x7f4ca8fbd9d0>>
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/IPython/core/interactiveshell.py", line 3807, in atexit_operations
    self.history_manager.end_session()
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/IPython/core/history.py", line 574, in end_session
    self.writeout_cache()
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/decorator/__init__.py", line 247, in fun
    return caller(func, *(extras + args), **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/IPython/core/history.py", line 58, in needs_sqlite
    return f(self, *a, **kw)
           ^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/IPython/core/history.py", line 780, in writeout_cache
    self._writeout_input_cache(conn)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/IPython/core/history.py", line 761, in _writeout_input_cache
    with conn:
sqlite3.ProgrammingError: SQLite objects created in a thread can only be used in that same thread. The object was created in thread id 139966594152000 and this is thread id 139967716122112.
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ cat custom_tasks_p4.py
from nornir import InitNornir
from nornir.core.task import Result
from nornir_utils.plugins.functions import print_result
from nornir_netmiko import netmiko_send_command


def my_task(task):
    changed = False
    if task.host.groups[0].name == "ios":
        cmd = "show run | i hostname"
        task.run(task=netmiko_send_command, command_string=cmd)
        changed = True
    elif task.host.groups[0].name == "junos":
        cmd = "show configuration system host-name "
        result = task.run(task=netmiko_send_command, command_string=cmd)
        changed = True

        import pdbr
        pdbr.set_trace()
    return Result(host=task.host, changed=changed, failed=False, result="ran command")


def main():
    nr = InitNornir(
        config_file="config.yaml",
        logging={"enabled": False},
        runner={"plugin": "threaded", "options": {"num_workers": 15}},
    )
    nr = nr.filter(name="srx2")
    result = nr.run(task=my_task)
    print_result(result)

    #import pdbr
    #pdbr.set_trace()


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ vi custom_tasks_p4.py
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ python custom_tasks_p4.py
my_task*************************************************************************
* arista1 ** changed : False ***************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
ran command
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* arista2 ** changed : False ***************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
ran command
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* arista3 ** changed : False ***************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
ran command
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* arista4 ** changed : False ***************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
ran command
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* cisco3 ** changed : True *****************************************************
vvvv my_task ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
ran command
---- netmiko_send_command ** changed : False ----------------------------------- INFO
hostname cisco3
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* cisco4 ** changed : True *****************************************************
vvvv my_task ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
ran command
---- netmiko_send_command ** changed : False ----------------------------------- INFO
hostname cisco4
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* nxos1 ** changed : False *****************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
ran command
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* nxos2 ** changed : False *****************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
ran command
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* srx2 ** changed : True *******************************************************
vvvv my_task ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
ran command
---- netmiko_send_command ** changed : False ----------------------------------- INFO
host-name srx2;

^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ vi custom_tasks_p4.py
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ cat custom_tasks_p4.py
from nornir import InitNornir
from nornir.core.task import Result
from nornir_utils.plugins.functions import print_result
from nornir_netmiko import netmiko_send_command


def my_task(task):
    changed = False
    if task.host.groups[0].name == "ios":
        cmd = "show run | i hostname"
        task.run(task=netmiko_send_command, command_string=cmd)
        changed = True
    elif task.host.groups[0].name == "junos":
        cmd = "show configuration system host-name "
        task.run(task=netmiko_send_command, command_string=cmd)
        changed = True

        #import pdbr
        #pdbr.set_trace()
    return Result(host=task.host, changed=changed, failed=False, result="ran command")


def main():
    nr = InitNornir(
        config_file="config.yaml",
        logging={"enabled": False},
        runner={"plugin": "threaded", "options": {"num_workers": 15}},
    )
    nr = nr.filter(name="srx2")
    result = nr.run(task=my_task)
    print_result(result)

    import pdbr
    pdbr.set_trace()


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ python custom_tasks_p4.py
my_task*************************************************************************
* srx2 ** changed : True *******************************************************
vvvv my_task ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
ran command
---- netmiko_send_command ** changed : False ----------------------------------- INFO
host-name srx2;

^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
None
> /home/niroshen/kirk-nor-notes/class4/custom_tasks_and_results/custom_tasks_p4.py(34)main()
     32
     33     import pdbr
---> 34     pdbr.set_trace()
     35
     36

(Pdbr) dir()
['__return__', 'nr', 'pdbr', 'result']
(Pdbr) result
AggregatedResult (my_task): {'srx2': MultiResult: [Result: "my_task", Result: "netmiko_send_command"]}
(Pdbr) result['srx2']
MultiResult: [Result: "my_task", Result: "netmiko_send_command"]
(Pdbr)
MultiResult: [Result: "my_task", Result: "netmiko_send_command"]
(Pdbr)
MultiResult: [Result: "my_task", Result: "netmiko_send_command"]
(Pdbr) result['srx2'][1]
Result: "netmiko_send_command"
(Pdbr) result['srx2'][1].result
'host-name srx2;\n'
(Pdbr) result['srx2'][0].result
'ran command'
(Pdbr) result['srx2'][1].changed
False
(Pdbr) result['srx2'][0].changed
True
(Pdbr) result['srx2'][1].failed
False
(Pdbr) result['srx2'][0].failed
False
(Pdbr) q
Traceback (most recent call last):
  File "/home/niroshen/kirk-nor-notes/class4/custom_tasks_and_results/custom_tasks_p4.py", line 38, in <module>
    main()
  File "/usr/lib64/python3.11/bdb.py", line 94, in trace_dispatch
    return self.dispatch_return(frame, arg)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.11/bdb.py", line 156, in dispatch_return
    if self.quitting: raise BdbQuit
                      ^^^^^^^^^^^^^
bdb.BdbQuit
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ ls -l ~/kirk-nor-notes/class3
total 16
drwxr-xr-x. 2 niroshen niroshen   142 Sep 13 20:03 inventory_filtering
drwxr-xr-x. 2 niroshen niroshen   163 Sep 13 02:08 inventory_preference
drwxr-xr-x. 2 niroshen niroshen 16384 Sep 21 06:27 my_terminal_logs
drwxr-xr-x. 2 niroshen niroshen    80 Sep 21 06:17 napalm_getters
drwxr-xr-x. 2 niroshen niroshen    63 Sep 21 05:56 netmiko_textfsm
drwxr-xr-x. 2 niroshen niroshen    61 Sep 14 06:29 nornir_pdb
drwxr-xr-x. 2 niroshen niroshen   139 Sep 14 02:51 resolution_and_preference_extras
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ ls -l ~/kirk-nor-notes/class3/my_terminal_logs/
total 332
-rw-r--r--. 1 niroshen niroshen  23548 Sep 13 02:11 02_inventory_resolution.log
-rw-r--r--. 1 niroshen niroshen  13317 Sep 13 20:41 03_inventory_filtering.log
-rw-r--r--. 1 niroshen niroshen   9839 Sep 14 03:01 04_resolution_and_preference_extras.log
-rw-r--r--. 1 niroshen niroshen  45774 Sep 14 06:32 05_nornir_pdb.log
-rw-r--r--. 1 niroshen niroshen 154015 Sep 21 06:12 0607_netmiko_textfsm.log
-rw-r--r--. 1 niroshen niroshen  78917 Sep 21 06:27 08_napalm_getters.log
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ ls
config.yaml  custom_tasks_p1.py  custom_tasks_p1.txt  custom_tasks_p2.py  custom_tasks_p3.py  custom_tasks_p3.txt  custom_tasks_p4.py  custom_tasks_p4.txt
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$
(py3_venv) [niroshen@norn19a custom_tasks_and_results]$ cd ..
(py3_venv) [niroshen@norn19a class4]$ ls
custom_tasks_and_results  napalm_configure  netmiko_config  netmiko_file_copy
(py3_venv) [niroshen@norn19a class4]$ mkdir my_terminal_logs
(py3_venv) [niroshen@norn19a class4]$ vi custom_tasks_and_results.log

