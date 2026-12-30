
(py3_venv) [niroshen@norn19a logging]$ cd ..
(py3_venv) [niroshen@norn19a class6]$ ls
ansible_vault  environment_variables  getpass_password  logging
enable_secret  failed_tasks           getpass_secret    troubleshooting
(py3_venv) [niroshen@norn19a class6]$ cd troubleshooting/
(py3_venv) [niroshen@norn19a troubleshooting]$ ls
config.yaml         groups.yaml  test_napalm_slog.py  test_netmiko_slog1.py
config_serial.yaml  hosts.yaml   test_netmiko_pdb.py  test_netmiko_slog2.py
(py3_venv) [niroshen@norn19a troubleshooting]$ vi test_netmiko_pdb.py
(py3_venv) [niroshen@norn19a troubleshooting]$ ls
config.yaml         groups.yaml  test_napalm_slog.py  test_netmiko_slog1.py
config_serial.yaml  hosts.yaml   test_netmiko_pdb.py  test_netmiko_slog2.py
(py3_venv) [niroshen@norn19a troubleshooting]$ cat config_serial.yaml
inventory:
  plugin: SimpleInventory
  options:
    host_file: "./hosts.yaml"
    group_file: "./groups.yaml"
    defaults_file: "~/nornir_inventory/defaults.yaml"

runner:
  plugin: serial
(py3_venv) [niroshen@norn19a troubleshooting]$ cat hosts.yaml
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
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$ cat groups.yaml
---
ios:
  platform: ios
  connection_options:
    netmiko:
      platform: cisco_ios
      extras: {}
      # extras:
      #  session_log: my_output.txt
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
(py3_venv) [niroshen@norn19a troubleshooting]$ ls
config.yaml         groups.yaml  test_napalm_slog.py  test_netmiko_slog1.py
config_serial.yaml  hosts.yaml   test_netmiko_pdb.py  test_netmiko_slog2.py
(py3_venv) [niroshen@norn19a troubleshooting]$ python test_netmiko_pdb.py
MultiResult: [Result: "netmiko_send_command"]
MultiResult: [Result: "netmiko_send_command"]
MultiResult: [Result: "netmiko_send_command"]
MultiResult: [Result: "netmiko_send_command"]
MultiResult: [Result: "netmiko_send_command"]
MultiResult: [Result: "netmiko_send_command"]
MultiResult: [Result: "netmiko_send_command"]
MultiResult: [Result: "netmiko_send_command"]
MultiResult: [Result: "netmiko_send_command"]
MultiResult: [Result: "netmiko_send_command"]
MultiResult: [Result: "netmiko_send_command"]
MultiResult: [Result: "netmiko_send_command"]
^CTraceback (most recent call last):
  File "/home/niroshen/kirk-nor-notes/class6/troubleshooting/test_netmiko_pdb.py", line 35, in <module>
    main()
  File "/home/niroshen/kirk-nor-notes/class6/troubleshooting/test_netmiko_pdb.py", line 25, in main
    agg_result = nr.run(task=uptime)
                 ^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/__init__.py", line 148, in run
    result = self.runner.run(run_task, run_on)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/plugins/runners/__init__.py", line 20, in run
    result[host.name] = task.copy().start(host)
                        ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py", line 102, in start
    r = self.task(self, **self.params)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/kirk-nor-notes/class6/troubleshooting/test_netmiko_pdb.py", line 17, in uptime
    multi_result = task.run(task=netmiko_send_command, command_string=cmd)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py", line 172, in run
    r = run_task.start(self.host)
        ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py", line 102, in start
    r = self.task(self, **self.params)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir_netmiko/tasks/netmiko_send_command.py", line 26, in netmiko_send_command
    net_connect = task.host.get_connection(CONNECTION_NAME, task.nornir.config)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/inventory.py", line 474, in get_connection
    self.open_connection(
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/inventory.py", line 526, in open_connection
    conn_obj.open(
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir_netmiko/connections/netmiko.py", line 59, in open
    connection = ConnectHandler(**parameters)
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/ssh_dispatcher.py", line 516, in ConnectHandler
    return ConnectionClass(*args, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 490, in __init__
    self._open()
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 495, in _open
    self.establish_connection()
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1139, in establish_connection
    self.remote_conn_pre.connect(**ssh_connect_params)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 449, in connect
    t.start_client(timeout=timeout)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 764, in start_client
    event.wait(0.1)
  File "/usr/lib64/python3.11/threading.py", line 629, in wait
    signaled = self._cond.wait(timeout)
               ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.11/threading.py", line 331, in wait
    gotit = waiter.acquire(True, timeout)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyboardInterrupt

(py3_venv) [niroshen@norn19a troubleshooting]$ cat test_netmiko_pdb.py
from nornir import InitNornir
from nornir_netmiko import netmiko_send_command


def uptime(task):
    cmd_mapper = {
        "ios": "show version | inc uptime",
        "eos": "show version | inc Uptime",
        "nxos": "show version | inc uptime",
        "junos": "show system uptime | match System",
    }
    host = task.host
    platform = host.platform
    cmd = cmd_mapper[platform]
    # import pdbr
    # pdbr.set_trace()
    multi_result = task.run(task=netmiko_send_command, command_string=cmd)
    print(multi_result)
    print(multi_result)
    print(multi_result)


def main():
    nr = InitNornir(config_file="config_serial.yaml")
    agg_result = nr.run(task=uptime)
    for hostname, multi_result in agg_result.items():
        print()
        print("-" * 40)
        print(f"{hostname}: {multi_result[1].result}")
        print("-" * 40)
        print()


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a troubleshooting]$ vi test_netmiko_pdb.py
(py3_venv) [niroshen@norn19a troubleshooting]$ vi test_netmiko_slog1.py
(py3_venv) [niroshen@norn19a troubleshooting]$ vi groups.yaml
(py3_venv) [niroshen@norn19a troubleshooting]$ ls test_netmiko_slog1.py
test_netmiko_slog1.py
(py3_venv) [niroshen@norn19a troubleshooting]$ ls
config.yaml         groups.yaml  nornir.log           test_netmiko_pdb.py    test_netmiko_slog2.py
config_serial.yaml  hosts.yaml   test_napalm_slog.py  test_netmiko_slog1.py
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$ ls -ltr
total 36
-rw-r--r--. 1 niroshen niroshen 1090 Dec 29 03:06 test_netmiko_slog2.py
-rw-r--r--. 1 niroshen niroshen  896 Dec 29 03:06 test_netmiko_slog1.py
-rw-r--r--. 1 niroshen niroshen  913 Dec 29 03:06 test_netmiko_pdb.py
-rw-r--r--. 1 niroshen niroshen  835 Dec 29 03:06 test_napalm_slog.py
-rw-r--r--. 1 niroshen niroshen  592 Dec 29 03:06 hosts.yaml
-rw-r--r--. 1 niroshen niroshen  190 Dec 29 03:06 config_serial.yaml
-rw-r--r--. 1 niroshen niroshen  223 Dec 29 03:06 config.yaml
-rw-r--r--. 1 niroshen niroshen  113 Dec 30 03:16 nornir.log
-rw-r--r--. 1 niroshen niroshen  719 Dec 30 03:25 groups.yaml
(py3_venv) [niroshen@norn19a troubleshooting]$ python test_netmiko_slog1.py
Traceback (most recent call last):
  File "/home/niroshen/kirk-nor-notes/class6/troubleshooting/test_netmiko_slog1.py", line 35, in <module>
    main()
  File "/home/niroshen/kirk-nor-notes/class6/troubleshooting/test_netmiko_slog1.py", line 22, in main
    nr = InitNornir(config_file="config_serial.yaml")
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/init_nornir.py", line 73, in InitNornir
    inventory=load_inventory(config),
              ^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/init_nornir.py", line 22, in load_inventory
    inv = inventory_plugin(**config.inventory.options).load()
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/plugins/inventory/simple.py", line 124, in load
    groups_dict = yml.load(f) or {}
                  ^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/ruamel/yaml/main.py", line 454, in load
    return constructor.get_single_data()
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/ruamel/yaml/constructor.py", line 117, in get_single_data
    node = self.composer.get_single_node()
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "_ruamel_yaml.pyx", line 706, in ruamel.yaml.clib._ruamel_yaml.CParser.get_single_node
  File "_ruamel_yaml.pyx", line 724, in ruamel.yaml.clib._ruamel_yaml.CParser._compose_document
  File "_ruamel_yaml.pyx", line 775, in ruamel.yaml.clib._ruamel_yaml.CParser._compose_node
  File "_ruamel_yaml.pyx", line 889, in ruamel.yaml.clib._ruamel_yaml.CParser._compose_mapping_node
  File "_ruamel_yaml.pyx", line 775, in ruamel.yaml.clib._ruamel_yaml.CParser._compose_node
  File "_ruamel_yaml.pyx", line 889, in ruamel.yaml.clib._ruamel_yaml.CParser._compose_mapping_node
  File "_ruamel_yaml.pyx", line 775, in ruamel.yaml.clib._ruamel_yaml.CParser._compose_node
  File "_ruamel_yaml.pyx", line 889, in ruamel.yaml.clib._ruamel_yaml.CParser._compose_mapping_node
  File "_ruamel_yaml.pyx", line 775, in ruamel.yaml.clib._ruamel_yaml.CParser._compose_node
  File "_ruamel_yaml.pyx", line 891, in ruamel.yaml.clib._ruamel_yaml.CParser._compose_mapping_node
  File "_ruamel_yaml.pyx", line 904, in ruamel.yaml.clib._ruamel_yaml.CParser._parse_next_event
ruamel.yaml.parser.ParserError: while parsing a block mapping
  in "groups.yaml", line 6, column 7
did not find expected key
  in "groups.yaml", line 8, column 8
(py3_venv) [niroshen@norn19a troubleshooting]$ ls
config.yaml         groups.yaml  nornir.log           test_netmiko_pdb.py    test_netmiko_slog2.py
config_serial.yaml  hosts.yaml   test_napalm_slog.py  test_netmiko_slog1.py
(py3_venv) [niroshen@norn19a troubleshooting]$ cat nornir.log
2026-12-30 03:16:31,210 -  nornir.core -     INFO -        run() - Running task 'uptime' with args {} on 9 hosts
(py3_venv) [niroshen@norn19a troubleshooting]$ vi test_netmiko_slog1.py
(py3_venv) [niroshen@norn19a troubleshooting]$ vi groups.yaml
(py3_venv) [niroshen@norn19a troubleshooting]$ python test_netmiko_slog1.py
MultiResult: [Result: "netmiko_send_command"]

----------------------------------------
cisco3: cisco3 uptime is 32 weeks, 6 days, 12 hours, 55 minutes
----------------------------------------

(py3_venv) [niroshen@norn19a troubleshooting]$ ls
config.yaml         groups.yaml  my_output.txt  test_napalm_slog.py  test_netmiko_slog1.py
config_serial.yaml  hosts.yaml   nornir.log     test_netmiko_pdb.py  test_netmiko_slog2.py
(py3_venv) [niroshen@norn19a troubleshooting]$ ls -lrt
total 40
-rw-r--r--. 1 niroshen niroshen 1090 Dec 29 03:06 test_netmiko_slog2.py
-rw-r--r--. 1 niroshen niroshen  896 Dec 29 03:06 test_netmiko_slog1.py
-rw-r--r--. 1 niroshen niroshen  913 Dec 29 03:06 test_netmiko_pdb.py
-rw-r--r--. 1 niroshen niroshen  835 Dec 29 03:06 test_napalm_slog.py
-rw-r--r--. 1 niroshen niroshen  592 Dec 29 03:06 hosts.yaml
-rw-r--r--. 1 niroshen niroshen  190 Dec 29 03:06 config_serial.yaml
-rw-r--r--. 1 niroshen niroshen  223 Dec 29 03:06 config.yaml
-rw-r--r--. 1 niroshen niroshen  718 Dec 30 03:28 groups.yaml
-rw-r--r--. 1 niroshen niroshen  226 Dec 30 03:28 nornir.log
-rw-r--r--. 1 niroshen niroshen  174 Dec 30 03:28 my_output.txt
(py3_venv) [niroshen@norn19a troubleshooting]$ cat my_output.txt



cisco3#
cisco3#terminal width 511
cisco3#terminal length 0
cisco3#
cisco3#
cisco3#show version | inc uptime
cisco3 uptime is 32 weeks, 6 days, 12 hours, 55 minutes
cisco3#(py3_venv) [niroshen@norn19a troubleshooting]$ vi groups.yaml
(py3_venv) [niroshen@norn19a troubleshooting]$ vi test_netmiko_slog2.py
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$ cat groups.yaml
---
ios:
  platform: ios
  connection_options:
    netmiko:
      platform: cisco_ios
      extras: {}
      #extras:
        #session_log: my_output.txt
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
(py3_venv) [niroshen@norn19a troubleshooting]$ cat test_netmiko_slog2.py
import pdbr  # noqa
from nornir import InitNornir
from nornir_netmiko import netmiko_send_command


def uptime(task):

    # pdbr.set_trace()

    # Dynamically set the session_log to be unique per host
    filename = f"{task.host}-output.txt"
    group_object = task.host.groups[0]
    group_object.connection_options["netmiko"].extras["session_log"] = filename

    cmd_mapper = {
        "ios": "show version | inc uptime",
        "eos": "show version | inc Uptime",
        "nxos": "show version | inc uptime",
        "junos": "show system uptime | match System",
    }
    host = task.host
    platform = host.platform
    cmd = cmd_mapper[platform]
    multi_result = task.run(task=netmiko_send_command, command_string=cmd)
    print(multi_result)


def main():
    nr = InitNornir(config_file="config_serial.yaml")
    agg_result = nr.run(task=uptime)
    for hostname, multi_result in agg_result.items():
        print()
        print("-" * 40)
        print(f"{hostname}: {multi_result[1].result}")
        print("-" * 40)
        print()


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$ python test_netmiko_slog2.py
MultiResult: [Result: "netmiko_send_command"]
MultiResult: [Result: "netmiko_send_command"]
MultiResult: [Result: "netmiko_send_command"]
MultiResult: [Result: "netmiko_send_command"]
MultiResult: [Result: "netmiko_send_command"]
MultiResult: [Result: "netmiko_send_command"]
MultiResult: [Result: "netmiko_send_command"]
MultiResult: [Result: "netmiko_send_command"]
MultiResult: [Result: "netmiko_send_command"]

----------------------------------------
cisco3: cisco3 uptime is 32 weeks, 6 days, 12 hours, 58 minutes
----------------------------------------


----------------------------------------
cisco4: cisco4 uptime is 2 years, 30 weeks, 3 days, 14 hours, 48 minutes
----------------------------------------


----------------------------------------
nxos1: Kernel uptime is 575 day(s), 10 hour(s), 46 minute(s), 2 second(s)

----------------------------------------


----------------------------------------
nxos2: Kernel uptime is 575 day(s), 10 hour(s), 5 minute(s), 39 second(s)

----------------------------------------


----------------------------------------
arista1: Uptime: 147 weeks, 6 days, 19 hours and 59 minutes
----------------------------------------


----------------------------------------
arista2: Uptime: 147 weeks, 6 days, 19 hours and 58 minutes
----------------------------------------


----------------------------------------
arista3: Uptime: 147 weeks, 6 days, 19 hours and 56 minutes
----------------------------------------


----------------------------------------
arista4: Uptime: 147 weeks, 6 days, 19 hours and 54 minutes
----------------------------------------


----------------------------------------
srx2: System booted: 2024-02-28 07:29:03 PST (147w6d 20:03 ago)

----------------------------------------

(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$ ls -lrt
total 76
-rw-r--r--. 1 niroshen niroshen 1090 Dec 29 03:06 test_netmiko_slog2.py
-rw-r--r--. 1 niroshen niroshen  896 Dec 29 03:06 test_netmiko_slog1.py
-rw-r--r--. 1 niroshen niroshen  913 Dec 29 03:06 test_netmiko_pdb.py
-rw-r--r--. 1 niroshen niroshen  835 Dec 29 03:06 test_napalm_slog.py
-rw-r--r--. 1 niroshen niroshen  592 Dec 29 03:06 hosts.yaml
-rw-r--r--. 1 niroshen niroshen  190 Dec 29 03:06 config_serial.yaml
-rw-r--r--. 1 niroshen niroshen  223 Dec 29 03:06 config.yaml
-rw-r--r--. 1 niroshen niroshen  174 Dec 30 03:28 my_output.txt
-rw-r--r--. 1 niroshen niroshen  719 Dec 30 03:29 groups.yaml
-rw-r--r--. 1 niroshen niroshen  339 Dec 30 03:31 nornir.log
-rw-r--r--. 1 niroshen niroshen  174 Dec 30 03:31 cisco3-output.txt
-rw-r--r--. 1 niroshen niroshen  183 Dec 30 03:31 cisco4-output.txt
-rw-r--r--. 1 niroshen niroshen 1849 Dec 30 03:31 nxos1-output.txt
-rw-r--r--. 1 niroshen niroshen 1835 Dec 30 03:31 nxos2-output.txt
-rw-r--r--. 1 niroshen niroshen  277 Dec 30 03:31 arista1-output.txt
-rw-r--r--. 1 niroshen niroshen  277 Dec 30 03:31 arista2-output.txt
-rw-r--r--. 1 niroshen niroshen  277 Dec 30 03:32 arista3-output.txt
-rw-r--r--. 1 niroshen niroshen  277 Dec 30 03:32 arista4-output.txt
-rw-r--r--. 1 niroshen niroshen 1262 Dec 30 03:32 srx2-output.txt
(py3_venv) [niroshen@norn19a troubleshooting]$ cat srx2-output.txt

--- JUNOS 12.1X46-D35.1 built 2015-05-14 23:19:08 UTC

***********************************************************************
**                                                                   **
**  WARNING: THIS DEVICE HAS BOOTED FROM THE BACKUP JUNOS IMAGE      **
**                                                                   **
**  It is possible that the primary copy of JUNOS failed to boot up  **
**  properly, and so this device has booted from the backup copy.    **
**                                                                   **
**  Please re-install JUNOS to recover the primary copy in case      **
**  it has been corrupted.                                           **
**                                                                   **
***********************************************************************

pyclass@srx2>

pyclass@srx2>

set cli screen-width 511
pyclass@srx2> set cli screen-width 511
Screen width set to 511

pyclass@srx2> set cli complete-on-space off
Disabling complete-on-space

pyclass@srx2> set cli screen-length 0
Screen length set to 0

pyclass@srx2>

pyclass@srx2>

pyclass@srx2> show system uptime | match System
System booted: 2024-02-28 07:29:03 PST (147w6d 20:03 ago)

pyclass@srx2> (py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$

