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

 System information as of Mon 14 Sep 09:46:21 UTC 2026

  System load:  0.0                Processes:              225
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
Last login: Tue Sep  8 12:50:47 2026 from 172.17.77.38
murugin4@mnct0-luas-vm-101:~$
murugin4@mnct0-luas-vm-101:~$
murugin4@mnct0-luas-vm-101:~$
murugin4@mnct0-luas-vm-101:~$
murugin4@mnct0-luas-vm-101:~$ ssh niroshen@norn19a.lasthop.io
niroshen@norn19a.lasthop.io's password:
Permission denied, please try again.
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
Last failed login: Mon Sep 14 02:46:36 PDT 2026 from 87.194.116.67 on ssh:notty
There was 1 failed login attempt since the last successful login.
Last login: Sun Sep 13 19:50:32 2026 from 80.177.207.80
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$ ls
VENV            ansible-hosts.ini  config.yaml   config_old.yaml  kirk-nor-notes  nornir.log        notes          python-libs
ansible-extras  collateral         config2.yaml  inventory        netmiko_tools   nornir_inventory  ntc-templates  tmp_ansible
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$ cd kirk-nor-notes/
(py3_venv) [niroshen@norn19a kirk-nor-notes]$ cd class3
(py3_venv) [niroshen@norn19a class3]$ ls
inventory_filtering  inventory_preference  my_terminal_logs  napalm_getters  netmiko_textfsm  nornir_pdb  resolution_and_preference_extras
(py3_venv) [niroshen@norn19a class3]$
(py3_venv) [niroshen@norn19a class3]$
(py3_venv) [niroshen@norn19a class3]$ cd resolution_and_preference_extras/
(py3_venv) [niroshen@norn19a resolution_and_preference_extras]$ ls
config.yaml  defaults.yaml  extras.txt  filtering.py  groups.yaml  hosts.yaml
(py3_venv) [niroshen@norn19a resolution_and_preference_extras]$ cat config.yaml
inventory:
  plugin: SimpleInventory
  options:
    host_file: "hosts.yaml"
    group_file: "groups.yaml"
    defaults_file: "defaults.yaml"
(py3_venv) [niroshen@norn19a resolution_and_preference_extras]$ cat hosts.yaml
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
(py3_venv) [niroshen@norn19a resolution_and_preference_extras]$ cat groups.yaml
---
sea: {}

ios:
  connection_options:
    netmiko:
      platform: cisco_ios

nxos:
  data:
    version: 9.0

eos:
  platform: arista_eos
(py3_venv) [niroshen@norn19a resolution_and_preference_extras]$ cat defaults.yaml
---
username: pyclass
password: bogus
(py3_venv) [niroshen@norn19a resolution_and_preference_extras]$ ls
config.yaml  defaults.yaml  extras.txt  filtering.py  groups.yaml  hosts.yaml
(py3_venv) [niroshen@norn19a resolution_and_preference_extras]$ cat filtering.py
import pdbr  # noqa
from nornir import InitNornir
from nornir.core.filter import F  # noqa


def main():
    nr = InitNornir(config_file="config.yaml")
    print(nr)
    # pdbr.set_trace()


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a resolution_and_preference_extras]$ vi filtering.py
(py3_venv) [niroshen@norn19a resolution_and_preference_extras]$ cat filtering.py
import pdbr  # noqa
from nornir import InitNornir
from nornir.core.filter import F  # noqa


def main():
    nr = InitNornir(config_file="config.yaml")
    print(nr)
    pdbr.set_trace()


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a resolution_and_preference_extras]$ python filtering.py
<nornir.core.Nornir object at 0x7f3939952850>
None
> /home/niroshen/kirk-nor-notes/class3/resolution_and_preference_extras/filtering.py(9)main()
      7     nr = InitNornir(config_file="config.yaml")
      8     print(nr)
----> 9     pdbr.set_trace()
     10
     11

(Pdbr) nr.inventory.hosts
{
    'cisco3': Host: cisco3,
    'cisco4': Host: cisco4,
    'nxos1': Host: nxos1,
    'nxos2': Host: nxos2,
    'arista3': Host: arista3,
    'arista4': Host: arista4
}
(Pdbr) nr.inventory.hosts['nxos1']
Host: nxos1
(Pdbr) nr.inventory.hosts['nxos1'].items()
dict_items([('role', 'somerole'), ('version', 9.0)])
(Pdbr) nr.inventory.hosts['nxos1'].data
{'role': 'somerole'}
(Pdbr) nr.inventory.hosts['nxos1']['role']
'somerole'
(Pdbr) nr.inventory.hosts['nxos1']['version']
9.0
(Pdbr) nxos_versions = nr.filter(version=9.0)
(Pdbr) nxos_versions.inventory.hosts
{'nxos1': Host: nxos1, 'nxos2': Host: nxos2}
(Pdbr) nxos_versions = nr.filter(role='somerole')
(Pdbr) nxos_versions.inventory.hosts
{'nxos1': Host: nxos1}
(Pdbr) q
Traceback (most recent call last):
  File "/home/niroshen/kirk-nor-notes/class3/resolution_and_preference_extras/filtering.py", line 13, in <module>
    main()
  File "/usr/lib64/python3.11/bdb.py", line 94, in trace_dispatch
    return self.dispatch_return(frame, arg)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.11/bdb.py", line 156, in dispatch_return
    if self.quitting: raise BdbQuit
                      ^^^^^^^^^^^^^
bdb.BdbQuit
(py3_venv) [niroshen@norn19a resolution_and_preference_extras]$
(py3_venv) [niroshen@norn19a resolution_and_preference_extras]$
(py3_venv) [niroshen@norn19a resolution_and_preference_extras]$
(py3_venv) [niroshen@norn19a resolution_and_preference_extras]$ cd ..
(py3_venv) [niroshen@norn19a class3]$ ls
inventory_filtering  inventory_preference  my_terminal_logs  napalm_getters  netmiko_textfsm  nornir_pdb  resolution_and_preference_extras
(py3_venv) [niroshen@norn19a class3]$ ls my_terminal_logs/
02_inventory_resolution.log  03_inventory_filtering.log
(py3_venv) [niroshen@norn19a class3]$ vi my_terminal_logs/04_resolution_and_preference_extras.log

