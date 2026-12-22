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

Updates Information Summary: available
    1 Security notice(s)
        1 Important Security notice(s)
Security: kernel-1:6.1.193-244.422.amzn2023.x86_64 is an installed security update
Security: kernel-1:6.1.193-244.421.amzn2023.x86_64 is the currently running version
Run "sudo dnf update" to apply all updates.

A newer release of "Amazon Linux" is available.
  Version 2023.12.20261219:
Run "/usr/bin/dnf check-release-update" for full release and version update info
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
Last login: Sat Dec 19 23:33:16 2026 from 62.56.17.140
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$ cd kirk-nor-notes/class4
(py3_venv) [niroshen@norn19a class4]$ ls
custom_tasks_and_results  my_terminal_logs  napalm_configure  netmiko_config  netmiko_file_copy
(py3_venv) [niroshen@norn19a class4]$ cd napalm_configure/
(py3_venv) [niroshen@norn19a napalm_configure]$ ls
arista1_loopback  arista2_loopback  config.yaml  napalm_configure.py
(py3_venv) [niroshen@norn19a napalm_configure]$ more arista1_loopback
interface loopback123
  ip address 1.2.3.4/32
  no shutdown
  description nornir was here!
(py3_venv) [niroshen@norn19a napalm_configure]$ more arista2_loopback
interface loopback123
  ip address 1.2.3.5/32
  no shutdown
  description and here too!
(py3_venv) [niroshen@norn19a napalm_configure]$ more config.yaml
inventory:
  plugin: SimpleInventory
  options:
    host_file: "~/nornir_inventory/hosts.yaml"
    group_file: "~/nornir_inventory/groups.yaml"
    defaults_file: "~/nornir_inventory/defaults.yaml"
(py3_venv) [niroshen@norn19a napalm_configure]$ vi napalm_configure.py
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$ python napalm_configure.py
napalm_configure****************************************************************
* arista1 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,6 +53,10 @@
 interface Ethernet7
    switchport access vlan 7
 !
+interface Loopback123
+   description nornir was here!
+   ip address 1.2.3.4/32
+!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista2 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,6 +53,10 @@
 interface Ethernet7
    switchport access vlan 7
 !
+interface Loopback123
+   description and here too!
+   ip address 1.2.3.5/32
+!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista2 ** changed : False ***************************************************
vvvv napalm_configure ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista1 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,6 +53,10 @@
 interface Ethernet7
    switchport access vlan 7
 !
+interface Loopback123
+   description nornir was here!
+   ip address 1.2.3.4/32
+!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(py3_venv) [niroshen@norn19a napalm_configure]$ vi napalm_configure.py
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$ python napalm_configure.py
Traceback (most recent call last):
  File "/home/niroshen/kirk-nor-notes/class4/napalm_configure/napalm_configure.py", line 60, in <module>
    main()
  File "/home/niroshen/kirk-nor-notes/class4/napalm_configure/napalm_configure.py", line 29, in main
    print_result(result)
                 ^^^^^^
UnboundLocalError: cannot access local variable 'result' where it is not associated with a value
(py3_venv) [niroshen@norn19a napalm_configure]$ vi napalm_configure.py
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$ vi napalm_configure.py
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$ python napalm_configure.py
napalm_configure****************************************************************
* arista1 ** changed : False ***************************************************
vvvv napalm_configure ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista2 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,10 +53,6 @@
 interface Ethernet7
    switchport access vlan 7
 !
-interface Loopback123
-   description and here too!
-   ip address 1.2.3.5/32
-!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista1 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,6 +53,10 @@
 interface Ethernet7
    switchport access vlan 7
 !
+interface Loopback123
+   description nornir was here!
+   ip address 1.2.3.4/32
+!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista2 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,6 +53,10 @@
 interface Ethernet7
    switchport access vlan 7
 !
+interface Loopback123
+   description and here too!
+   ip address 1.2.3.5/32
+!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista2 ** changed : False ***************************************************
vvvv napalm_configure ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista1 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,6 +53,10 @@
 interface Ethernet7
    switchport access vlan 7
 !
+interface Loopback123
+   description nornir was here!
+   ip address 1.2.3.4/32
+!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(py3_venv) [niroshen@norn19a napalm_configure]$ vi napalm_configure.py
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$ python napalm_configure.py
napalm_configure****************************************************************
* arista1 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,10 +53,6 @@
 interface Ethernet7
    switchport access vlan 7
 !
-interface Loopback123
-   description nornir was here!
-   ip address 1.2.3.4/32
-!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista2 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,10 +53,6 @@
 interface Ethernet7
    switchport access vlan 7
 !
-interface Loopback123
-   description and here too!
-   ip address 1.2.3.5/32
-!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista1 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,6 +53,10 @@
 interface Ethernet7
    switchport access vlan 7
 !
+interface Loopback123
+   description nornir was here!
+   ip address 1.2.3.4/32
+!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista2 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,6 +53,10 @@
 interface Ethernet7
    switchport access vlan 7
 !
+interface Loopback123
+   description and here too!
+   ip address 1.2.3.5/32
+!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista1 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,10 +53,6 @@
 interface Ethernet7
    switchport access vlan 7
 !
-interface Loopback123
-   description nornir was here!
-   ip address 1.2.3.4/32
-!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista2 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,10 +53,6 @@
 interface Ethernet7
    switchport access vlan 7
 !
-interface Loopback123
-   description and here too!
-   ip address 1.2.3.5/32
-!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista2 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,6 +53,10 @@
 interface Ethernet7
    switchport access vlan 7
 !
+interface Loopback123
+   description and here too!
+   ip address 1.2.3.5/32
+!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista2 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,6 +53,10 @@
 interface Ethernet7
    switchport access vlan 7
 !
+interface Loopback123
+   description and here too!
+   ip address 1.2.3.5/32
+!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista1 ** changed : False ***************************************************
vvvv napalm_configure ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$ vi napalm_configure.py
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$ vi napalm_configure.py
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$ python napalm_configure.py
napalm_configure****************************************************************
* arista1 ** changed : False ***************************************************
vvvv napalm_configure ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista2 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,10 +53,6 @@
 interface Ethernet7
    switchport access vlan 7
 !
-interface Loopback123
-   description and here too!
-   ip address 1.2.3.5/32
-!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista1 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,6 +53,10 @@
 interface Ethernet7
    switchport access vlan 7
 !
+interface Loopback123
+   description nornir was here!
+   ip address 1.2.3.4/32
+!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista2 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,6 +53,10 @@
 interface Ethernet7
    switchport access vlan 7
 !
+interface Loopback123
+   description and here too!
+   ip address 1.2.3.5/32
+!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista1 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,10 +53,6 @@
 interface Ethernet7
    switchport access vlan 7
 !
-interface Loopback123
-   description nornir was here!
-   ip address 1.2.3.4/32
-!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista2 ** changed : False ***************************************************
vvvv napalm_configure ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista2 ** changed : False ***************************************************
vvvv napalm_configure ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista1 ** changed : False ***************************************************
vvvv napalm_configure ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$ vi napalm_configure.py
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$ cat napalm_configure.py
from nornir import InitNornir
from nornir_utils.plugins.functions import print_result
from nornir_napalm.plugins.tasks import napalm_get
from nornir_napalm.plugins.tasks import napalm_configure


arista1_loopback = """interface loopback123
  ip address 1.2.3.4/32
  no shutdown
  description nornir was here!"""

arista2_loopback = """interface loopback123
  ip address 1.2.3.5/32
  no shutdown
  description and here too!"""

test_loopback = "this isnt a loopback!"


def main():
    nr = InitNornir(config_file="config.yaml", logging={"enabled": False})
    arista1 = nr.filter(name="arista1")
    arista2 = nr.filter(name="arista2")

    # import pdbr
    # pdbr.set_trace()

    result = arista1.run(task=napalm_configure, configuration="no interface loopback123")
    print_result(result)
    result = arista2.run(task=napalm_configure, configuration="no interface loopback123")
    print_result(result)

    result = arista1.run(task=napalm_configure, configuration=arista1_loopback)
    print_result(result)

    result = arista2.run(task=napalm_configure, filename="arista2_loopback")
    print_result(result)

    # Commenting out the "failure" test
    # result = arista1.run(task=napalm_configure, configuration=test_loopback)
    # print_result(result)

    #result = arista1.run(task=napalm_configure, configuration="no interface loopback123")
    #print_result(result)
    result = arista2.run(task=napalm_configure, configuration="no interface loopback123")
    print_result(result)

    result = arista2.run(
        task=napalm_configure, configuration=arista2_loopback, dry_run=True
    )
    print_result(result)

    result = arista2.run(
        task=napalm_configure, configuration=arista2_loopback, dry_run=False
    )
    print_result(result)

    result = arista1.run(task=napalm_get, getters=["config"], retrieve="running")
    arista1_running = result["arista1"].result["config"]["running"]

    arista1.run(task=napalm_configure, configuration="no interface loopback123")

    result = arista1.run(
        task=napalm_configure, configuration=arista1_running, replace=True
    )
    print_result(result)


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$ python napalm_configure.py
napalm_configure****************************************************************
* arista1 ** changed : False ***************************************************
vvvv napalm_configure ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista2 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,10 +53,6 @@
 interface Ethernet7
    switchport access vlan 7
 !
-interface Loopback123
-   description and here too!
-   ip address 1.2.3.5/32
-!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista1 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,6 +53,10 @@
 interface Ethernet7
    switchport access vlan 7
 !
+interface Loopback123
+   description nornir was here!
+   ip address 1.2.3.4/32
+!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista2 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,6 +53,10 @@
 interface Ethernet7
    switchport access vlan 7
 !
+interface Loopback123
+   description and here too!
+   ip address 1.2.3.5/32
+!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista2 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,10 +53,6 @@
 interface Ethernet7
    switchport access vlan 7
 !
-interface Loopback123
-   description and here too!
-   ip address 1.2.3.5/32
-!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista2 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,6 +53,10 @@
 interface Ethernet7
    switchport access vlan 7
 !
+interface Loopback123
+   description and here too!
+   ip address 1.2.3.5/32
+!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista2 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,6 +53,10 @@
 interface Ethernet7
    switchport access vlan 7
 !
+interface Loopback123
+   description and here too!
+   ip address 1.2.3.5/32
+!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista1 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,6 +53,10 @@
 interface Ethernet7
    switchport access vlan 7
 !
+interface Loopback123
+   description nornir was here!
+   ip address 1.2.3.4/32
+!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$ vi napalm_configure.py
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$ history | grep netmiko
   62  cd nornir_netmiko_plugins/
   64  cat netmiko_show_ip.py
  473  cd netmiko_enable/
  475  vi netmiko_enable.py
  509  mv 0607_netmiko_textfsm.log 0607_netmiko_textfsm.py
  644  cd netmiko_textfsm/
  867  cd netmiko_textfsm/
  913  cd netmiko_file_copy/
  933  netmiko-show --cmd "dir | test_file4.txt" cisco3
  934  netmiko-show --cmd "dir | inc test_file4.txt" cisco3
  935  netmiko-show --cmd "dir | inc test_file4.txt" cisco
  939  vi my_terminal_logs/netmiko_file_copy1.py
  944  cd netmiko_file_copy/
  954  netmiko-show --cmd "dir | inc test_file4.txt" arista
  955  netmiko-show --cmd "dir flash:/test_file4.txt" arista
  956  netmiko-show --cmd "dir bootflash:/test_file4.txt" nxos
  957  netmiko-show --cmd "dir bootflash:/test_file4.txt" junos
  958  netmiko-show --cmd "dir bootflash:/test_file4.txt" srx
  960  vi ../my_terminal_logs/netmiko_file_copy02.py
  962  mv ../my_terminal_logs/netmiko_file_copy1.py ../my_terminal_logs/netmiko_file_copy01.py
  973  cd netmiko_config/
  989  vi my_terminal_logs/netmiko_config.py
 1022  history | grep netmiko
(py3_venv) [niroshen@norn19a napalm_configure]$ netmiko-show --cmd "show run int lo123" arista

╭─ arista1 ───────────────────────╮
│                                 │
│ interface Loopback123           │
│    description nornir was here! │
│    ip address 1.2.3.4/32        │
│                                 │
╰─────────────────────────────────╯


╭─ arista2 ────────────────────╮
│                              │
│ interface Loopback123        │
│    description and here too! │
│    ip address 1.2.3.5/32     │
│                              │
╰──────────────────────────────╯


╭─ arista3 ─╮
│           │
│           │
│           │
╰───────────╯


╭─ arista4 ─╮
│           │
│           │
│           │
╰───────────╯

(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$ python napalm_configure.py
napalm_configure****************************************************************
* arista1 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,10 +53,6 @@
 interface Ethernet7
    switchport access vlan 7
 !
-interface Loopback123
-   description nornir was here!
-   ip address 1.2.3.4/32
-!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista2 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,10 +53,6 @@
 interface Ethernet7
    switchport access vlan 7
 !
-interface Loopback123
-   description and here too!
-   ip address 1.2.3.5/32
-!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista1 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,6 +53,10 @@
 interface Ethernet7
    switchport access vlan 7
 !
+interface Loopback123
+   description nornir was here!
+   ip address 1.2.3.4/32
+!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista2 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,6 +53,10 @@
 interface Ethernet7
    switchport access vlan 7
 !
+interface Loopback123
+   description and here too!
+   ip address 1.2.3.5/32
+!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista2 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,10 +53,6 @@
 interface Ethernet7
    switchport access vlan 7
 !
-interface Loopback123
-   description and here too!
-   ip address 1.2.3.5/32
-!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista2 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,6 +53,10 @@
 interface Ethernet7
    switchport access vlan 7
 !
+interface Loopback123
+   description and here too!
+   ip address 1.2.3.5/32
+!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista2 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,6 +53,10 @@
 interface Ethernet7
    switchport access vlan 7
 !
+interface Loopback123
+   description and here too!
+   ip address 1.2.3.5/32
+!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_configure****************************************************************
* arista1 ** changed : True ****************************************************
vvvv napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
@@ -53,6 +53,10 @@
 interface Ethernet7
    switchport access vlan 7
 !
+interface Loopback123
+   description nornir was here!
+   ip address 1.2.3.4/32
+!
 interface Management1
    shutdown
 !
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
(py3_venv) [niroshen@norn19a napalm_configure]$
:wq

