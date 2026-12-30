
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$ ls -ltr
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
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$ rm *output*
(py3_venv) [niroshen@norn19a troubleshooting]$ ls -ltr
total 36
-rw-r--r--. 1 niroshen niroshen 1090 Dec 29 03:06 test_netmiko_slog2.py
-rw-r--r--. 1 niroshen niroshen  896 Dec 29 03:06 test_netmiko_slog1.py
-rw-r--r--. 1 niroshen niroshen  913 Dec 29 03:06 test_netmiko_pdb.py
-rw-r--r--. 1 niroshen niroshen  835 Dec 29 03:06 test_napalm_slog.py
-rw-r--r--. 1 niroshen niroshen  592 Dec 29 03:06 hosts.yaml
-rw-r--r--. 1 niroshen niroshen  190 Dec 29 03:06 config_serial.yaml
-rw-r--r--. 1 niroshen niroshen  223 Dec 29 03:06 config.yaml
-rw-r--r--. 1 niroshen niroshen  719 Dec 30 03:29 groups.yaml
-rw-r--r--. 1 niroshen niroshen  339 Dec 30 03:31 nornir.log
(py3_venv) [niroshen@norn19a troubleshooting]$ cat test_napalm_slog.py
import ipdb  # noqa
from nornir import InitNornir
from nornir.core.filter import F
from nornir_napalm.plugins.tasks import napalm_get


def napalm_custom(task):

    # ipdb.set_trace()

    # Dynamically set the session_log to be unique per host
    filename = f"{task.host}-output.txt"
    group_object = task.host.groups[0]
    group_object.connection_options["napalm"].extras["optional_args"][
        "session_log"
    ] = filename

    results = task.run(task=napalm_get, getters=["facts"])
    print(results)


if __name__ == "__main__":
    nr = InitNornir(config_file="config_serial.yaml")
    nr = nr.filter(F(groups__contains="ios"))
    results = nr.run(task=napalm_custom)

    print()
    for k, v in results.items():
        print("-" * 50)
        print(k)
        print(v[1].result)
        print("-" * 50)
    print()
(py3_venv) [niroshen@norn19a troubleshooting]$ python test_napalm_slog.py
MultiResult: [Result: "napalm_get"]
MultiResult: [Result: "napalm_get"]

--------------------------------------------------
cisco3
{'facts': {'uptime': 19919460.0, 'vendor': 'Cisco', 'os_version': 'ISR Software (ARMV8EL_LINUX_IOSD-UNIVERSALK9_IAS-M), Version 16.12.3, RELEASE SOFTWARE (fc5)', 'serial_number': 'FGL222290LB', 'model': 'C1111-4P', 'hostname': 'cisco3', 'fqdn': 'cisco3.not set', 'interface_list': ['GigabitEthernet0/0/0', 'GigabitEthernet0/0/1', 'GigabitEthernet0/1/0', 'GigabitEthernet0/1/1', 'GigabitEthernet0/1/2', 'GigabitEthernet0/1/3', 'Vlan1']}}
--------------------------------------------------
--------------------------------------------------
cisco4
{'facts': {'uptime': 81529260.0, 'vendor': 'Cisco', 'os_version': 'ISR Software (ARMV8EL_LINUX_IOSD-UNIVERSALK9_IAS-M), Version 16.12.3, RELEASE SOFTWARE (fc5)', 'serial_number': 'FGL223392W1', 'model': 'C1111-4P', 'hostname': 'cisco4', 'fqdn': 'cisco4.not set', 'interface_list': ['GigabitEthernet0/0/0', 'GigabitEthernet0/0/1', 'GigabitEthernet0/1/0', 'GigabitEthernet0/1/1', 'GigabitEthernet0/1/2', 'GigabitEthernet0/1/3', 'Vlan1']}}
--------------------------------------------------

(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$ ls
cisco3-output.txt  config.yaml         groups.yaml  nornir.log           test_netmiko_pdb.py    test_netmiko_slog2.py
cisco4-output.txt  config_serial.yaml  hosts.yaml   test_napalm_slog.py  test_netmiko_slog1.py
(py3_venv) [niroshen@norn19a troubleshooting]$ ls -ltr
total 52
-rw-r--r--. 1 niroshen niroshen 1090 Dec 29 03:06 test_netmiko_slog2.py
-rw-r--r--. 1 niroshen niroshen  896 Dec 29 03:06 test_netmiko_slog1.py
-rw-r--r--. 1 niroshen niroshen  913 Dec 29 03:06 test_netmiko_pdb.py
-rw-r--r--. 1 niroshen niroshen  835 Dec 29 03:06 test_napalm_slog.py
-rw-r--r--. 1 niroshen niroshen  592 Dec 29 03:06 hosts.yaml
-rw-r--r--. 1 niroshen niroshen  190 Dec 29 03:06 config_serial.yaml
-rw-r--r--. 1 niroshen niroshen  223 Dec 29 03:06 config.yaml
-rw-r--r--. 1 niroshen niroshen  719 Dec 30 03:29 groups.yaml
-rw-r--r--. 1 niroshen niroshen  459 Dec 30 03:44 nornir.log
-rw-r--r--. 1 niroshen niroshen 4332 Dec 30 03:44 cisco3-output.txt
-rw-r--r--. 1 niroshen niroshen 4347 Dec 30 03:44 cisco4-output.txt
(py3_venv) [niroshen@norn19a troubleshooting]$ cat cisco3-output.txt



cisco3#
cisco3#terminal width 511
cisco3#terminal length 0
cisco3#
cisco3#
cisco3#
cisco3#show version
Cisco IOS XE Software, Version 16.12.03
Cisco IOS Software [Gibraltar], ISR Software (ARMV8EL_LINUX_IOSD-UNIVERSALK9_IAS-M), Version 16.12.3, RELEASE SOFTWARE (fc5)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2020 by Cisco Systems, Inc.
Compiled Mon 09-Mar-20 20:31 by mcpre


Cisco IOS-XE software, Copyright (c) 2005-2020 by cisco Systems, Inc.
All rights reserved.  Certain components of Cisco IOS-XE software are
licensed under the GNU General Public License ("GPL") Version 2.0.  The
software code licensed under GPL Version 2.0 is free software that comes
with ABSOLUTELY NO WARRANTY.  You can redistribute and/or modify such
GPL code under the terms of GPL Version 2.0.  For more details, see the
documentation or "License Notice" file accompanying the IOS-XE software,
or the applicable URL provided on the flyer accompanying the IOS-XE
software.


ROM: IOS-XE ROMMON

cisco3 uptime is 32 weeks, 6 days, 13 hours, 11 minutes
Uptime for this control processor is 32 weeks, 6 days, 13 hours, 13 minutes
System returned to ROM by Reload Command at 15:29:40 PDT Wed May 13 2026
System restarted at 15:32:57 PDT Wed May 13 2026
System image file is "bootflash:c1100-universalk9_ias.16.12.03.SPA.bin"
Last reload reason: Reload Command



This product contains cryptographic features and is subject to United
States and local country laws governing import, export, transfer and
use. Delivery of Cisco cryptographic products does not imply
third-party authority to import, export, distribute or use encryption.
Importers, exporters, distributors and users are responsible for
compliance with U.S. and local country laws. By using this product you
agree to comply with applicable laws and regulations. If you are unable
to comply with U.S. and local laws, return this product immediately.

A summary of U.S. laws governing Cisco cryptographic products may be found at:
http://www.cisco.com/wwl/export/crypto/tool/stqrg.html

If you require further assistance please contact us by sending email to
export@cisco.com.



Suite License Information for Module:'esg'

--------------------------------------------------------------------------------
Suite                 Suite Current         Type           Suite Next reboot
--------------------------------------------------------------------------------
FoundationSuiteK9     None                  Smart License  None
securityk9
appxk9


Technology Package License Information:

-----------------------------------------------------------------
Technology    Technology-package           Technology-package
              Current       Type           Next reboot
------------------------------------------------------------------
appxk9           None             Smart License    None
securityk9       None             Smart License    None
ipbase           ipbasek9         Smart License    ipbasek9

The current throughput level is unthrottled


Smart Licensing Status: REGISTERED/AUTHORIZED

cisco C1111-4P (1RU) processor with 1401823K/6147K bytes of memory.
Processor board ID FGL222290LB
1 Virtual Ethernet interface
6 Gigabit Ethernet interfaces
32768K bytes of non-volatile configuration memory.
4194304K bytes of physical memory.
2863103K bytes of flash memory at bootflash:.
0K bytes of WebUI ODM Files at webui:.

Configuration register is 0x2102

cisco3#
cisco3#show hosts
Default domain is not set
Name servers are 1.1.1.1, 1.0.0.1
NAME  TTL  CLASS   TYPE      DATA/ADDRESS
-----------------------------------------

cisco3#
cisco3#show ip interface brief
Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0/0   10.220.88.22    YES NVRAM  up                    up
GigabitEthernet0/0/1   unassigned      YES NVRAM  administratively down down
GigabitEthernet0/1/0   unassigned      YES unset  down                  down
GigabitEthernet0/1/1   unassigned      YES unset  down                  down
GigabitEthernet0/1/2   unassigned      YES unset  down                  down
GigabitEthernet0/1/3   unassigned      YES unset  down                  down
Vlan1                  unassigned      YES unset  up                    down
cisco3#(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$ cat cisco4-output.txt



cisco4#
cisco4#terminal width 511
cisco4#terminal length 0
cisco4#
cisco4#
cisco4#
cisco4#show version
Cisco IOS XE Software, Version 16.12.03
Cisco IOS Software [Gibraltar], ISR Software (ARMV8EL_LINUX_IOSD-UNIVERSALK9_IAS-M), Version 16.12.3, RELEASE SOFTWARE (fc5)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2020 by Cisco Systems, Inc.
Compiled Mon 09-Mar-20 20:31 by mcpre


Cisco IOS-XE software, Copyright (c) 2005-2020 by cisco Systems, Inc.
All rights reserved.  Certain components of Cisco IOS-XE software are
licensed under the GNU General Public License ("GPL") Version 2.0.  The
software code licensed under GPL Version 2.0 is free software that comes
with ABSOLUTELY NO WARRANTY.  You can redistribute and/or modify such
GPL code under the terms of GPL Version 2.0.  For more details, see the
documentation or "License Notice" file accompanying the IOS-XE software,
or the applicable URL provided on the flyer accompanying the IOS-XE
software.


ROM: IOS-XE ROMMON

cisco4 uptime is 2 years, 30 weeks, 3 days, 15 hours, 1 minute
Uptime for this control processor is 2 years, 30 weeks, 3 days, 15 hours, 3 minutes
System returned to ROM by Reload Command at 13:39:53 PDT Thu May 30 2024
System restarted at 13:43:11 PDT Thu May 30 2024
System image file is "bootflash:c1100-universalk9_ias.16.12.03.SPA.bin"
Last reload reason: Reload Command



This product contains cryptographic features and is subject to United
States and local country laws governing import, export, transfer and
use. Delivery of Cisco cryptographic products does not imply
third-party authority to import, export, distribute or use encryption.
Importers, exporters, distributors and users are responsible for
compliance with U.S. and local country laws. By using this product you
agree to comply with applicable laws and regulations. If you are unable
to comply with U.S. and local laws, return this product immediately.

A summary of U.S. laws governing Cisco cryptographic products may be found at:
http://www.cisco.com/wwl/export/crypto/tool/stqrg.html

If you require further assistance please contact us by sending email to
export@cisco.com.



Suite License Information for Module:'esg'

--------------------------------------------------------------------------------
Suite                 Suite Current         Type           Suite Next reboot
--------------------------------------------------------------------------------
FoundationSuiteK9     None                  Smart License  None
securityk9
appxk9


Technology Package License Information:

-----------------------------------------------------------------
Technology    Technology-package           Technology-package
              Current       Type           Next reboot
------------------------------------------------------------------
appxk9           None             Smart License    None
securityk9       None             Smart License    None
ipbase           ipbasek9         Smart License    ipbasek9

The current throughput level is unthrottled


Smart Licensing Status: REGISTERED/AUTHORIZED

cisco C1111-4P (1RU) processor with 1401823K/6147K bytes of memory.
Processor board ID FGL223392W1
1 Virtual Ethernet interface
6 Gigabit Ethernet interfaces
32768K bytes of non-volatile configuration memory.
4194304K bytes of physical memory.
2863103K bytes of flash memory at bootflash:.
0K bytes of WebUI ODM Files at webui:.

Configuration register is 0x2102

cisco4#
cisco4#show hosts
Default domain is not set
Name servers are 1.1.1.1, 1.0.0.1
NAME  TTL  CLASS   TYPE      DATA/ADDRESS
-----------------------------------------

cisco4#
cisco4#show ip interface brief
Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0/0   10.220.88.23    YES NVRAM  up                    up
GigabitEthernet0/0/1   unassigned      YES unset  administratively down down
GigabitEthernet0/1/0   unassigned      YES unset  down                  down
GigabitEthernet0/1/1   unassigned      YES unset  down                  down
GigabitEthernet0/1/2   unassigned      YES unset  down                  down
GigabitEthernet0/1/3   unassigned      YES unset  down                  down
Vlan1                  unassigned      YES unset  up                    down
cisco4#(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$
(py3_venv) [niroshen@norn19a troubleshooting]$

