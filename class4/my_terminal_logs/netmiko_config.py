.
(py3_venv) [niroshen@norn19a class4]$ ls
custom_tasks_and_results  my_terminal_logs  napalm_configure  netmiko_config  netmiko_file_copy
(py3_venv) [niroshen@norn19a class4]$ cd netmiko_config/
(py3_venv) [niroshen@norn19a netmiko_config]$ ls
cfg_cleanup.py  config.yaml  nxos  test_cfg1.py  test_cfg2.py  test_cfg3.py
(py3_venv) [niroshen@norn19a netmiko_config]$
(py3_venv) [niroshen@norn19a netmiko_config]$
(py3_venv) [niroshen@norn19a netmiko_config]$
(py3_venv) [niroshen@norn19a netmiko_config]$ cat test_cfg1.py
from nornir import InitNornir
from nornir_netmiko import netmiko_send_config


if __name__ == "__main__":

    nr = InitNornir(config_file="config.yaml")
    nr = nr.filter(name="nxos1")

    # Direct inline configs
    commands = ["interface loopback90", "ip address 172.31.90.1/32"]

    # import pdbr
    # pdbr.set_trace()
    results = nr.run(task=netmiko_send_config, config_commands=commands)
    print(results["nxos1"][0].result)
(py3_venv) [niroshen@norn19a netmiko_config]$
(py3_venv) [niroshen@norn19a netmiko_config]$ python test_cfg1.py
 configure terminal
Enter configuration commands, one per line. End with CNTL/Z.

nxos1(config)#  interface loopback90

nxos1(config-if)# ip address 172.31.90.1/32

nxos1(config-if)#  end

nxos1#
(py3_venv) [niroshen@norn19a netmiko_config]$ cat test_cfg2.py
from nornir import InitNornir
from nornir_netmiko import netmiko_send_config


def custom_config(task):

    # import pdbr
    # pdbr.set_trace()
    print(task.host)

    # To force enable mode
    net_connect = task.host.get_connection("netmiko", task.nornir.config)
    net_connect.enable()
    print(net_connect.global_delay_factor)
    print(net_connect.fast_cli)

    # Direct inline configs
    commands = ["interface loopback90", "ip address 172.31.90.1/32"]
    results = task.run(task=netmiko_send_config, config_commands=commands)
    print(results[0].result)


if __name__ == "__main__":

    nr = InitNornir(
        config_file="config.yaml", runner={"plugin": "serial", "options": {}}
    )
    nr = nr.filter(name="nxos1")
    nr.run(task=custom_config)
(py3_venv) [niroshen@norn19a netmiko_config]$ python test_cfg2.py
nxos1
0.1
True
 configure terminal
Enter configuration commands, one per line. End with CNTL/Z.

nxos1(config)#  interface loopback90

nxos1(config-if)# ip address 172.31.90.1/32

nxos1(config-if)#  end

nxos1#
(py3_venv) [niroshen@norn19a netmiko_config]$ cat test_cfg3.py
from nornir import InitNornir
from nornir_netmiko import netmiko_send_config
from nornir.core.filter import F


def custom_config(task):

    print(task.host)
    hostname = task.host.name
    groupname = task.host.groups[0].name

    # From external file
    # import pdbr
    # pdbr.set_trace()
    file_name = f"{groupname}/{hostname}-intf.txt"
    print(file_name)
    results = task.run(task=netmiko_send_config, config_file=file_name)
    print(results)


if __name__ == "__main__":

    nr = InitNornir(
        config_file="config.yaml", runner={"plugin": "serial", "options": {}}
    )
    nr = nr.filter(F(groups__contains="nxos"))
    nr.run(task=custom_config)
(py3_venv) [niroshen@norn19a netmiko_config]$ ls
cfg_cleanup.py  config.yaml  nornir.out  nxos  test_cfg1.py  test_cfg2.py  test_cfg3.py
(py3_venv) [niroshen@norn19a netmiko_config]$ ls -l nxos/
total 16
-rw-r--r--. 1 niroshen niroshen 48 Sep 28 01:36 nxos1-cleanup.txt
-rw-r--r--. 1 niroshen niroshen 49 Sep 28 01:36 nxos1-intf.txt
-rw-r--r--. 1 niroshen niroshen 24 Sep 28 01:36 nxos2-cleanup.txt
-rw-r--r--. 1 niroshen niroshen 49 Sep 28 01:36 nxos2-intf.txt
(py3_venv) [niroshen@norn19a netmiko_config]$ python test_cfg3.py
nxos1
nxos/nxos1-intf.txt
MultiResult: [Result: "netmiko_send_config"]
nxos2
nxos/nxos2-intf.txt
MultiResult: [Result: "netmiko_send_config"]
(py3_venv) [niroshen@norn19a netmiko_config]$ cat cfg_cleanup.py
from nornir import InitNornir
from nornir_netmiko import netmiko_send_config
from nornir.core.filter import F


def custom_config(task):

    print(task.host)
    hostname = task.host.name
    groupname = task.host.groups[0].name

    # From external file
    file_name = f"{groupname}/{hostname}-cleanup.txt"
    print(file_name)
    results = task.run(task=netmiko_send_config, config_file=file_name)
    print("-" * 40)
    print(results[0].result)
    print("-" * 40)


if __name__ == "__main__":

    nr = InitNornir(config_file="config.yaml")
    nr = nr.filter(F(groups__contains="nxos"))
    nr.run(task=custom_config)
(py3_venv) [niroshen@norn19a netmiko_config]$
(py3_venv) [niroshen@norn19a netmiko_config]$
(py3_venv) [niroshen@norn19a netmiko_config]$ python cfg_cleanup.py
nxos1
nxos/nxos1-cleanup.txt
nxos2
nxos/nxos2-cleanup.txt
----------------------------------------
 configure terminal
Enter configuration commands, one per line. End with CNTL/Z.

nxos1(config)#  no interface loopback90

nxos1(config)# no interface loopback91

nxos1(config)#  end

nxos1#
----------------------------------------
----------------------------------------
 configure terminal
Enter configuration commands, one per line. End with CNTL/Z.

nxos2(config)#  no interface loopback92

nxos2(config)#  end
nxos2#
----------------------------------------
(py3_venv) [niroshen@norn19a netmiko_config]$

