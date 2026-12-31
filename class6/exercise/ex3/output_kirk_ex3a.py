
(py3_venv) [niroshen@norn19a ex2]$
(py3_venv) [niroshen@norn19a ex2]$ cd ..
(py3_venv) [niroshen@norn19a exercise]$ mkdir ex3
(py3_venv) [niroshen@norn19a exercise]$ vi ex3a.py
(py3_venv) [niroshen@norn19a exercise]$ cp ex1/config.yaml ex3
(py3_venv) [niroshen@norn19a exercise]$ mv ex3a.py ex3
(py3_venv) [niroshen@norn19a exercise]$ cd ex3
(py3_venv) [niroshen@norn19a ex3]$ ls
config.yaml  ex3a.py
(py3_venv) [niroshen@norn19a ex3]$ vi config.yaml
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$ python ex3a.py
(py3_venv) [niroshen@norn19a ex3]$ cat ../ex2/ex2c.py
from nornir import InitNornir
from nornir_jinja2.plugins.tasks import template_file
from nornir_jinja2.plugins.tasks import template_string  # noqa
from nornir.core.filter import F
from nornir_utils.plugins.functions import print_result
from nornir.core.exceptions import NornirSubTaskError
from nornir.core.task import Result

def my_task(task):
    #import pdbr; pdbr.set_trace()
    try:
        render = task.run(
            task=template_file, template="nxos.j2", path=".", **task.host
        )
    except NornirSubTaskError:
        task.results.pop()
        msg = "Encountered Jinja2 error"
        return Result(
            changed=False,
            diff=None,
            result=msg,
            host=task.host,
            failed=False,
            exception=None,
        )

    #print(render[0].result)


def main():
    #nr = InitNornir(config_file="config.yaml", logging={"enabled": False})
    nr = InitNornir(
        config_file="config.yaml",
        runner={"plugin": "serial", "options": {}}
    )

    nr = nr.filter(F(groups__contains="nxos"))
    #import pdbr; pdbr.set_trace()

    agg_result = nr.run(task=my_task)
    import pdbr; pdbr.set_trace()
    print_result(agg_result)


if __name__ == "__main__":
    main()

(py3_venv) [niroshen@norn19a ex3]$ vi ex3a.py
(py3_venv) [niroshen@norn19a ex3]$ python ex3a.py
netmiko_send_command************************************************************
* arista1 ** changed : False ***************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
          Mac Address Table
------------------------------------------------------------------

Vlan    Mac Address       Type        Ports      Moves   Last Move
----    -----------       ----        -----      -----   ---------
   1    0024.c4e9.48ae    DYNAMIC     Et1        1       119 days, 15:58:56 ago
   1    00ac.fc59.97f2    DYNAMIC     Et1        1       0:02:07 ago
   1    c07b.bc65.2735    DYNAMIC     Et1        1       1036 days, 20:00:44 ago
   1    ec38.739e.2f08    DYNAMIC     Et1        1       0:08:31 ago
Total Mac Addresses for this criterion: 4

          Multicast Mac Address Table
------------------------------------------------------------------

Vlan    Mac Address       Type        Ports
----    -----------       ----        -----
Total Mac Addresses for this criterion: 0
^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* arista2 ** changed : False ***************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
          Mac Address Table
------------------------------------------------------------------

Vlan    Mac Address       Type        Ports      Moves   Last Move
----    -----------       ----        -----      -----   ---------
   1    0024.c4e9.48ae    DYNAMIC     Et1        1       119 days, 16:00:21 ago
   1    c07b.bc65.2735    DYNAMIC     Et1        1       1036 days, 19:58:44 ago
   1    ec38.739e.2f08    DYNAMIC     Et1        1       0:08:31 ago
Total Mac Addresses for this criterion: 3

          Multicast Mac Address Table
------------------------------------------------------------------

Vlan    Mac Address       Type        Ports
----    -----------       ----        -----
Total Mac Addresses for this criterion: 0
^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* arista3 ** changed : False ***************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
          Mac Address Table
------------------------------------------------------------------

Vlan    Mac Address       Type        Ports      Moves   Last Move
----    -----------       ----        -----      -----   ---------
   1    0024.c4e9.48ae    DYNAMIC     Et1        1       119 days, 16:02:30 ago
   1    c07b.bc65.2735    DYNAMIC     Et1        1       1036 days, 19:56:44 ago
   1    ec38.739e.2f08    DYNAMIC     Et1        1       0:08:31 ago
Total Mac Addresses for this criterion: 3

          Multicast Mac Address Table
------------------------------------------------------------------

Vlan    Mac Address       Type        Ports
----    -----------       ----        -----
Total Mac Addresses for this criterion: 0
^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* arista4 ** changed : False ***************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
          Mac Address Table
------------------------------------------------------------------

Vlan    Mac Address       Type        Ports      Moves   Last Move
----    -----------       ----        -----      -----   ---------
   1    0024.c4e9.48ae    DYNAMIC     Et1        1       119 days, 15:58:56 ago
   1    00aa.fc05.b513    DYNAMIC     Et1        1       0:02:07 ago
   1    c07b.bc65.2735    DYNAMIC     Et1        1       1036 days, 19:54:44 ago
   1    ec38.739e.2f08    DYNAMIC     Et1        1       0:08:31 ago
Total Mac Addresses for this criterion: 4

          Multicast Mac Address Table
------------------------------------------------------------------

Vlan    Mac Address       Type        Ports
----    -----------       ----        -----
Total Mac Addresses for this criterion: 0
^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$ printenv | grep NORNIR
NORNIR_PASSWORD=88newclass
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$ mv ex3a.py kirk_ex3a.py
(py3_venv) [niroshen@norn19a ex3]$ ls
config.yaml  kirk_ex3a.py  output.txt
(py3_venv) [niroshen@norn19a ex3]$ cat kirk_ex3a.py
from getpass import getpass
import os
from nornir import InitNornir
from nornir.core.filter import F
from nornir_netmiko import netmiko_send_command
from nornir_utils.plugins.functions import print_result


# Environment variable for automated testing purposes
if os.environ.get("NORNIR_PASSWORD", False):
    PASSWORD = os.environ["NORNIR_PASSWORD"]
else:
    PASSWORD = getpass()


def main():
    nr = InitNornir(config_file="config.yaml")
    nr = nr.filter(F(groups__contains="eos"))
    for hostname, host_obj in nr.inventory.hosts.items():
        host_obj.password = PASSWORD
    agg_result = nr.run(task=netmiko_send_command, command_string="show mac address-table")
    print_result(agg_result)

if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$ printenv | grep NORNIR
NORNIR_PASSWORD=88newclass
(py3_venv) [niroshen@norn19a ex3]$ unset NORNIR_PASSWORD
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$ printenv | grep NORNIR
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$ python kirk_ex3a.py
Password:
netmiko_send_command************************************************************
* arista1 ** changed : False ***************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
          Mac Address Table
------------------------------------------------------------------

Vlan    Mac Address       Type        Ports      Moves   Last Move
----    -----------       ----        -----      -----   ---------
   1    0024.c4e9.48ae    DYNAMIC     Et1        1       119 days, 16:04:04 ago
   1    00ac.fc59.97f2    DYNAMIC     Et1        1       0:07:15 ago
   1    6464.9be8.08c8    DYNAMIC     Et1        1       0:04:15 ago
   1    c07b.bc65.2735    DYNAMIC     Et1        1       1036 days, 20:05:52 ago
Total Mac Addresses for this criterion: 4

          Multicast Mac Address Table
------------------------------------------------------------------

Vlan    Mac Address       Type        Ports
----    -----------       ----        -----
Total Mac Addresses for this criterion: 0
^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* arista2 ** changed : False ***************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
          Mac Address Table
------------------------------------------------------------------

Vlan    Mac Address       Type        Ports      Moves   Last Move
----    -----------       ----        -----      -----   ---------
   1    0024.c4e9.48ae    DYNAMIC     Et1        1       119 days, 16:05:28 ago
   1    00ac.fc59.97f2    DYNAMIC     Et1        1       0:02:27 ago
   1    6464.9be8.08c8    DYNAMIC     Et1        1       0:04:15 ago
   1    c07b.bc65.2735    DYNAMIC     Et1        1       1036 days, 20:03:52 ago
Total Mac Addresses for this criterion: 4

          Multicast Mac Address Table
------------------------------------------------------------------

Vlan    Mac Address       Type        Ports
----    -----------       ----        -----
Total Mac Addresses for this criterion: 0
^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* arista3 ** changed : False ***************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
          Mac Address Table
------------------------------------------------------------------

Vlan    Mac Address       Type        Ports      Moves   Last Move
----    -----------       ----        -----      -----   ---------
   1    0024.c4e9.48ae    DYNAMIC     Et1        1       119 days, 16:07:38 ago
   1    00ac.fc59.97f2    DYNAMIC     Et1        1       0:02:27 ago
   1    6464.9be8.08c8    DYNAMIC     Et1        1       0:04:15 ago
   1    c07b.bc65.2735    DYNAMIC     Et1        1       1036 days, 20:01:52 ago
Total Mac Addresses for this criterion: 4

          Multicast Mac Address Table
------------------------------------------------------------------

Vlan    Mac Address       Type        Ports
----    -----------       ----        -----
Total Mac Addresses for this criterion: 0
^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* arista4 ** changed : False ***************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
          Mac Address Table
------------------------------------------------------------------

Vlan    Mac Address       Type        Ports      Moves   Last Move
----    -----------       ----        -----      -----   ---------
   1    0024.c4e9.48ae    DYNAMIC     Et1        1       119 days, 16:04:04 ago
   1    6464.9be8.08c8    DYNAMIC     Et1        1       0:04:15 ago
   1    a093.5141.b780    DYNAMIC     Et1        1       0:02:27 ago
   1    c07b.bc65.2735    DYNAMIC     Et1        1       1036 days, 19:59:52 ago
Total Mac Addresses for this criterion: 4

          Multicast Mac Address Table
------------------------------------------------------------------

Vlan    Mac Address       Type        Ports
----    -----------       ----        -----
Total Mac Addresses for this criterion: 0
^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$

