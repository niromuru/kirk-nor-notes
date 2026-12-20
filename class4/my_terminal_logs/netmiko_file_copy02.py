
(py3_venv) [niroshen@norn19a class4]$ pwd
/home/niroshen/kirk-nor-notes/class4
(py3_venv) [niroshen@norn19a class4]$ ls
custom_tasks_and_results  my_terminal_logs  napalm_configure  netmiko_config  netmiko_file_copy
(py3_venv) [niroshen@norn19a class4]$ cd netmiko_file_copy/
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ ls
config.yaml  eos  ios  junos  nornir.out  nxos  test_copy1.py  test_copy2.py  test_copy3.py  test_get.py
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ vi test_copy2.py
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ vi test_copy3.py
(py3_venv) [niroshen@norn19a netmiko_file_copy]$
(py3_venv) [niroshen@norn19a netmiko_file_copy]$
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ mv eos/test_file1.txt eos/test_file4.txt
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ mv junos/test_file1.txt junos/test_file4.txt
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ mv nxos/test_file1.txt nxos/test_file4.txt
(py3_venv) [niroshen@norn19a netmiko_file_copy]$
(py3_venv) [niroshen@norn19a netmiko_file_copy]$
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ cat test_copy2.py
from nornir import InitNornir
from nornir_netmiko import netmiko_file_transfer
from nornir.core.filter import F


def file_copy(task):
    # Obtain the group_name
    group_name = task.host.groups[0].name

    # Set the filename based on the platform (ios, eos, et cetera)
    base_file = "test_file1.txt"
    source_file = f"{group_name}/{base_file}"
    dest_file = base_file

    # Transfer the file
    results = task.run(
        netmiko_file_transfer,
        source_file=source_file,
        dest_file=dest_file,
        direction="put",
    )

    print()
    print("-" * 40)
    print(task.host)
    print(source_file)
    if results[0].changed is False:
        print("File not transferred: correct file is already on the device")
    else:
        print("File transferred")

    if results[0].result is True:
        print("Remote file exists and is correct")
    print("-" * 40)
    print()


if __name__ == "__main__":

    nr = InitNornir(config_file="config.yaml")
    nr = nr.filter(F(groups__contains="ios") | F(groups__contains="eos"))
    results = nr.run(task=file_copy)
(py3_venv) [niroshen@norn19a netmiko_file_copy]$
(py3_venv) [niroshen@norn19a netmiko_file_copy]$
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ cat test_copy3.py
from nornir import InitNornir
from nornir_netmiko import netmiko_file_transfer


def file_copy(task):
    # Obtain the group_name
    group_name = task.host.groups[0].name

    # Set the filename based on the platform (ios, eos, et cetera)
    base_file = "test_file4.txt"
    source_file = f"{group_name}/{base_file}"
    dest_file = base_file

    # Transfer the file
    results = task.run(
        netmiko_file_transfer,
        source_file=source_file,
        dest_file=dest_file,
        direction="put",
    )

    print()
    print("-" * 40)
    print(task.host)
    print(source_file)
    print()
    if results[0].changed is False:
        print("File not transferred: correct file is already on the device")
    else:
        print("File transferred")

    if results[0].result is True:
        print("Remote file exists and is correct")
    print("-" * 40)
    print()


if __name__ == "__main__":

    nr = InitNornir(config_file="config.yaml")
    results = nr.run(task=file_copy)
(py3_venv) [niroshen@norn19a netmiko_file_copy]$
(py3_venv) [niroshen@norn19a netmiko_file_copy]$
(py3_venv) [niroshen@norn19a netmiko_file_copy]$
(py3_venv) [niroshen@norn19a netmiko_file_copy]$
(py3_venv) [niroshen@norn19a netmiko_file_copy]$
(py3_venv) [niroshen@norn19a netmiko_file_copy]$
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ python test_copy3.py

----------------------------------------
cisco4
ios/test_file4.txt

File not transferred: correct file is already on the device
Remote file exists and is correct
----------------------------------------


----------------------------------------
arista3
eos/test_file4.txt

File transferred
Remote file exists and is correct
----------------------------------------


----------------------------------------
cisco3
ios/test_file4.txt

File not transferred: correct file is already on the device
Remote file exists and is correct
----------------------------------------


----------------------------------------
arista1
eos/test_file4.txt

File transferred
Remote file exists and is correct
----------------------------------------


----------------------------------------
arista2
eos/test_file4.txt

File transferred
Remote file exists and is correct
----------------------------------------


----------------------------------------
arista4
eos/test_file4.txt

File transferred
Remote file exists and is correct
----------------------------------------


----------------------------------------
srx2
junos/test_file4.txt

File transferred
Remote file exists and is correct
----------------------------------------


----------------------------------------
nxos1
nxos/test_file4.txt

File transferred
Remote file exists and is correct
----------------------------------------


----------------------------------------
nxos2
nxos/test_file4.txt

File transferred
Remote file exists and is correct
----------------------------------------

(py3_venv) [niroshen@norn19a netmiko_file_copy]$ netmiko-show --cmd "dir | inc test_file4.txt" arista

╭─ arista1 ───────╮
│                 │
│ % Invalid input │
│                 │
╰─────────────────╯


╭─ arista2 ───────╮
│                 │
│ % Invalid input │
│                 │
╰─────────────────╯


╭─ arista3 ───────╮
│                 │
│ % Invalid input │
│                 │
╰─────────────────╯


╭─ arista4 ───────╮
│                 │
│ % Invalid input │
│                 │
╰─────────────────╯

(py3_venv) [niroshen@norn19a netmiko_file_copy]$ netmiko-show --cmd "dir flash:/test_file4.txt" arista

╭─ arista1 ──────────────────────────────────────────────────────╮
│                                                                │
│ Directory of flash:/test_file4.txt                             │
│                                                                │
│        -rw-          11           Dec 20 00:38  test_file4.txt │
│                                                                │
│ 4093313024 bytes total (3032510464 bytes free)                 │
│                                                                │
╰────────────────────────────────────────────────────────────────╯


╭─ arista2 ──────────────────────────────────────────────────────╮
│                                                                │
│ Directory of flash:/test_file4.txt                             │
│                                                                │
│        -rw-          11           Dec 20 00:38  test_file4.txt │
│                                                                │
│ 4093313024 bytes total (3032510464 bytes free)                 │
│                                                                │
╰────────────────────────────────────────────────────────────────╯


╭─ arista3 ──────────────────────────────────────────────────────╮
│                                                                │
│ Directory of flash:/test_file4.txt                             │
│                                                                │
│        -rw-          11           Dec 20 00:38  test_file4.txt │
│                                                                │
│ 4093313024 bytes total (3032862720 bytes free)                 │
│                                                                │
╰────────────────────────────────────────────────────────────────╯


╭─ arista4 ──────────────────────────────────────────────────────╮
│                                                                │
│ Directory of flash:/test_file4.txt                             │
│                                                                │
│        -rw-          11           Dec 20 00:38  test_file4.txt │
│                                                                │
│ 4093313024 bytes total (3032850432 bytes free)                 │
│                                                                │
╰────────────────────────────────────────────────────────────────╯

(py3_venv) [niroshen@norn19a netmiko_file_copy]$ netmiko-show --cmd "dir bootflash:/test_file4.txt" nxos

╭─ nxos1 ─────────────────────────────────────────────╮
│                                                     │
│          11    Dec 20 08:38:29 2026  test_file4.txt │
│                                                     │
│ Usage for bootflash://sup-local                     │
│  1545621504 bytes used                              │
│  1924489216 bytes free                              │
│  3470110720 bytes total                             │
│                                                     │
│                                                     │
╰─────────────────────────────────────────────────────╯


╭─ nxos2 ─────────────────────────────────────────────╮
│                                                     │
│          11    Dec 20 08:38:31 2026  test_file4.txt │
│                                                     │
│ Usage for bootflash://sup-local                     │
│  1515511808 bytes used                              │
│  1954598912 bytes free                              │
│  3470110720 bytes total                             │
│                                                     │
│                                                     │
╰─────────────────────────────────────────────────────╯

(py3_venv) [niroshen@norn19a netmiko_file_copy]$ netmiko-show --cmd "dir bootflash:/test_file4.txt" junos
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/bin/netmiko-show", line 8, in <module>
    sys.exit(main_ep())
             ^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/cli_tools/netmiko_show.py", line 21, in main_ep
    sys.exit(main(sys.argv[1:]))
             ^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/cli_tools/netmiko_show.py", line 47, in main
    for device_name, device_params in devices.items():
                                      ^^^^^^^^^^^^^
AttributeError: 'str' object has no attribute 'items'
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ netmiko-show --cmd "dir bootflash:/test_file4.txt" srx
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/bin/netmiko-show", line 8, in <module>
    sys.exit(main_ep())
             ^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/cli_tools/netmiko_show.py", line 21, in main_ep
    sys.exit(main(sys.argv[1:]))
             ^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/cli_tools/netmiko_show.py", line 47, in main
    for device_name, device_params in devices.items():
                                      ^^^^^^^^^^^^^
AttributeError: 'str' object has no attribute 'items'
(py3_venv) [niroshen@norn19a netmiko_file_copy]$
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ netmiko-show --cmd "dir bootflash:/test_file4.txt" srx
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/bin/netmiko-show", line 8, in <module>
    sys.exit(main_ep())
             ^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/cli_tools/netmiko_show.py", line 21, in main_ep
    sys.exit(main(sys.argv[1:]))
             ^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/cli_tools/netmiko_show.py", line 47, in main
    for device_name, device_params in devices.items():
                                      ^^^^^^^^^^^^^
AttributeError: 'str' object has no attribute 'items'
(py3_venv) [niroshen@norn19a netmiko_file_copy]$
(py3_venv) [niroshen@norn19a netmiko_file_copy]$
(py3_venv) [niroshen@norn19a netmiko_file_copy]$
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ ls
config.yaml  eos  ios  junos  nornir.out  nxos  test_copy1.py  test_copy2.py  test_copy3.py  test_get.py
(py3_venv) [niroshen@norn19a netmiko_file_copy]$

