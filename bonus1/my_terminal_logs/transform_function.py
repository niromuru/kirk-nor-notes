
(py3_venv) [niroshen@norn19a ansible_inventory]$ cd ..
(py3_venv) [niroshen@norn19a bonus1]$ ls
ansible_inventory  napalm_direct_task  netmiko_direct_task  netmiko_napalm     netmiko_ssh_keys   netmiko_telnet
my_terminal_logs   napalm_nxos_ssh     netmiko_multiline    netmiko_prompting  netmiko_ssh_proxy  transform_function
(py3_venv) [niroshen@norn19a bonus1]$ cd transform_function/
(py3_venv) [niroshen@norn19a transform_function]$
(py3_venv) [niroshen@norn19a transform_function]$ ls
ansible  simple
(py3_venv) [niroshen@norn19a transform_function]$ cd simple/
(py3_venv) [niroshen@norn19a simple]$ ls
config.yaml  config_transform.yaml  nornir_transform.py  nornir_transform2.py
(py3_venv) [niroshen@norn19a simple]$ cat config.yaml
inventory:
  plugin: SimpleInventory
  options:
    host_file: "~/nornir_inventory/hosts.yaml"
    group_file: "~/nornir_inventory/groups.yaml"
    defaults_file: "~/nornir_inventory/defaults.yaml"

logging:
  enabled: False
(py3_venv) [niroshen@norn19a simple]$ cat config_transform.yaml
inventory:
  plugin: SimpleInventory
  transform_function: transform_func
  options:
    host_file: "~/nornir_inventory/hosts.yaml"
    group_file: "~/nornir_inventory/groups.yaml"
    defaults_file: "~/nornir_inventory/defaults.yaml"

logging:
  enabled: False
(py3_venv) [niroshen@norn19a simple]$ cat nornir_transform.py
import os
from nornir import InitNornir


def transform_automation_user(host):
    host.username = "automaton"
    host.password = os.environ.get("AUTOMATION_USER_PASSWORD", "bogus")


def main():
    nr = InitNornir(config_file="config.yaml")
    # Transform functions are overly complicated in 3.x...just do it yourself
    for host in nr.inventory.hosts.values():
        transform_automation_user(host)
    print(f"{nr.inventory.hosts['srx2'].username}")


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a simple]$ python nornir_transform.py
automaton
(py3_venv) [niroshen@norn19a simple]$
(py3_venv) [niroshen@norn19a simple]$
(py3_venv) [niroshen@norn19a simple]$ ls
config.yaml  config_transform.yaml  nornir_transform.py  nornir_transform2.py
(py3_venv) [niroshen@norn19a simple]$ vi nornir_transform.py
(py3_venv) [niroshen@norn19a simple]$ vi nornir_transform.py
(py3_venv) [niroshen@norn19a simple]$ cat nornir_transform.py
import os
from nornir import InitNornir


def transform_automation_user(host):
    host.username = "automaton"
    host.password = os.environ.get("AUTOMATION_USER_PASSWORD", "bogus")


def main():
    nr = InitNornir(config_file="config.yaml")
    # Transform functions are overly complicated in 3.x...just do it yourself
#   for host in nr.inventory.hosts.values():
#       transform_automation_user(host)
    print(f"{nr.inventory.hosts['srx2'].username}")
    print(f"{nr.inventory.hosts['srx2'].password}")


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a simple]$
(py3_venv) [niroshen@norn19a simple]$
(py3_venv) [niroshen@norn19a simple]$ python nornir_transform.py
pyclass
88newclass
(py3_venv) [niroshen@norn19a simple]$
(py3_venv) [niroshen@norn19a simple]$
(py3_venv) [niroshen@norn19a simple]$ export NORNIR_INVENTORY_TRANSFORM_FUNCTION=nornir_transform.transform_automation_user
(py3_venv) [niroshen@norn19a simple]$ printenv | grep NORNIR
NORNIR_INVENTORY_TRANSFORM_FUNCTION=nornir_transform.transform_automation_user
NORNIR_PASSWORD=88newclass
(py3_venv) [niroshen@norn19a simple]$
(py3_venv) [niroshen@norn19a simple]$
(py3_venv) [niroshen@norn19a simple]$ python nornir_transform.py
Traceback (most recent call last):
  File "/home/niroshen/kirk-nor-notes/bonus1/transform_function/simple/nornir_transform.py", line 20, in <module>
    main()
  File "/home/niroshen/kirk-nor-notes/bonus1/transform_function/simple/nornir_transform.py", line 11, in main
    nr = InitNornir(config_file="config.yaml")
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/init_nornir.py", line 73, in InitNornir
    inventory=load_inventory(config),
              ^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/init_nornir.py", line 26, in load_inventory
    transform_function = TransformFunctionRegister.get_plugin(
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/plugins/register.py", line 69, in get_plugin
    raise PluginNotRegistered(f"plugin {name!r} is not registered")
nornir.core.exceptions.PluginNotRegistered: plugin 'nornir_transform.transform_automation_user' is not registered
(py3_venv) [niroshen@norn19a simple]$
(py3_venv) [niroshen@norn19a simple]$
(py3_venv) [niroshen@norn19a simple]$
(py3_venv) [niroshen@norn19a simple]$
(py3_venv) [niroshen@norn19a simple]$
(py3_venv) [niroshen@norn19a simple]$
(py3_venv) [niroshen@norn19a simple]$ export NORNIR_INVENTORY_TRANSFORM_FUNCTION=transform_automation_user
(py3_venv) [niroshen@norn19a simple]$
(py3_venv) [niroshen@norn19a simple]$
(py3_venv) [niroshen@norn19a simple]$ printenv | grep NORNIR
NORNIR_INVENTORY_TRANSFORM_FUNCTION=transform_automation_user
NORNIR_PASSWORD=88newclass
(py3_venv) [niroshen@norn19a simple]$
(py3_venv) [niroshen@norn19a simple]$
(py3_venv) [niroshen@norn19a simple]$ vi nornir_transform.py
(py3_venv) [niroshen@norn19a simple]$
(py3_venv) [niroshen@norn19a simple]$
(py3_venv) [niroshen@norn19a simple]$ python nornir_transform.py
  File "/home/niroshen/kirk-nor-notes/bonus1/transform_function/simple/nornir_transform.py", line 11
    TransformFunctionRegister.register(
                                      ^
SyntaxError: '(' was never closed
(py3_venv) [niroshen@norn19a simple]$ vi nornir_transform.py
(py3_venv) [niroshen@norn19a simple]$
(py3_venv) [niroshen@norn19a simple]$
(py3_venv) [niroshen@norn19a simple]$ cat nornir_transform.py
import os
from nornir import InitNornir
from nornir.core.plugins.inventory import TransformFunctionRegister

def transform_automation_user(host):
    host.username = "automaton"
    host.password = os.environ.get("AUTOMATION_USER_PASSWORD", "bogus")


def main():
    TransformFunctionRegister.register(
        "transform_automation_user", transform_automation_user
    )
    nr = InitNornir(config_file="config.yaml")
    # Transform functions are overly complicated in 3.x...just do it yourself
#   for host in nr.inventory.hosts.values():
#       transform_automation_user(host)
    print(f"{nr.inventory.hosts['srx2'].username}")
    print(f"{nr.inventory.hosts['srx2'].password}")


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a simple]$
(py3_venv) [niroshen@norn19a simple]$
(py3_venv) [niroshen@norn19a simple]$
(py3_venv) [niroshen@norn19a simple]$ python nornir_transform.py
automaton
bogus
(py3_venv) [niroshen@norn19a simple]$ cd ..
(py3_venv) [niroshen@norn19a transform_function]$ cd ansible/
(py3_venv) [niroshen@norn19a ansible]$
(py3_venv) [niroshen@norn19a ansible]$
(py3_venv) [niroshen@norn19a ansible]$ cat config.yaml
inventory:
  plugin: AnsibleInventory
  options:
    hostsfile: "inventory.yaml"

logging:
  enabled: False
(py3_venv) [niroshen@norn19a ansible]$ ls
config.yaml  config_transform.yaml  group_vars  inventory.yaml  nornir_transform.py  nornir_transform2.py
(py3_venv) [niroshen@norn19a ansible]$
(py3_venv) [niroshen@norn19a ansible]$
(py3_venv) [niroshen@norn19a ansible]$ cat config_transform.yaml
inventory:
  plugin: AnsibleInventory
  options:
    hostsfile: "inventory.yaml"
  transform_function: transform_func

logging:
  enabled: False
(py3_venv) [niroshen@norn19a ansible]$ ls group_vars/
all.yaml  eos.yaml  ios.yaml  junos.yaml  nxos.yaml
(py3_venv) [niroshen@norn19a ansible]$ cat inventory.yaml
---
all:
  children:
    eos:
      hosts:
        arista1:
          ansible_host: arista1.lasthop.io
        arista2:
          ansible_host: arista2.lasthop.io
        arista3:
          ansible_host: arista3.lasthop.io
        arista4:
          ansible_host: arista4.lasthop.io
    ios:
      hosts:
        cisco3:
          ansible_host: cisco3.lasthop.io
        cisco4:
          ansible_host: cisco4.lasthop.io
    nxos:
      hosts:
        nxos1:
          ansible_host: nxos1.lasthop.io
        nxos2:
          ansible_host: nxos2.lasthop.io
    junos:
      hosts:
        srx2:
          ansible_host: srx2.lasthop.io
(py3_venv) [niroshen@norn19a ansible]$
(py3_venv) [niroshen@norn19a ansible]$ ls
config.yaml  config_transform.yaml  group_vars  inventory.yaml  nornir_transform.py  nornir_transform2.py
(py3_venv) [niroshen@norn19a ansible]$ cat nornir_transform.py
from nornir import InitNornir


def transform_ansible(host):
    if "nxos" == host.groups[0].name:
        napalm_params = host.get_connection_parameters("napalm")
        napalm_params.port = 8443
        host.connection_options["napalm"] = napalm_params


def main():
    nr = InitNornir(config_file="config.yaml")
    napalm_params = nr.inventory.hosts["nxos1"].get_connection_parameters("napalm")

    # Transform functions are overly complicated in 3.X...just do it yourself
    for host in nr.inventory.hosts.values():
        transform_ansible(host)

    napalm_params = nr.inventory.hosts["nxos1"].get_connection_parameters("napalm")
    print(napalm_params.dict())


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a ansible]$ printenv | grep NORNIRM
(py3_venv) [niroshen@norn19a ansible]$ printenv | grep NORNIR
NORNIR_INVENTORY_TRANSFORM_FUNCTION=transform_automation_user
NORNIR_PASSWORD=88newclass
(py3_venv) [niroshen@norn19a ansible]$ unset NORNIR_INVENTORY_TRANSFORM_FUNCTION
(py3_venv) [niroshen@norn19a ansible]$ printenv | grep NORNIR
NORNIR_PASSWORD=88newclass
(py3_venv) [niroshen@norn19a ansible]$ export NORNIR_INVENTORY_TRANSFORM_FUNCTION=transform_automation_user
(py3_venv) [niroshen@norn19a ansible]$ printenv | grep NORNIR
NORNIR_INVENTORY_TRANSFORM_FUNCTION=transform_automation_user
NORNIR_PASSWORD=88newclass
(py3_venv) [niroshen@norn19a ansible]$ python nornir_transform.py
Traceback (most recent call last):
  File "/home/niroshen/kirk-nor-notes/bonus1/transform_function/ansible/nornir_transform.py", line 24, in <module>
    main()
  File "/home/niroshen/kirk-nor-notes/bonus1/transform_function/ansible/nornir_transform.py", line 12, in main
    nr = InitNornir(config_file="config.yaml")
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/init_nornir.py", line 73, in InitNornir
    inventory=load_inventory(config),
              ^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/init_nornir.py", line 26, in load_inventory
    transform_function = TransformFunctionRegister.get_plugin(
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/plugins/register.py", line 69, in get_plugin
    raise PluginNotRegistered(f"plugin {name!r} is not registered")
nornir.core.exceptions.PluginNotRegistered: plugin 'transform_automation_user' is not registered
(py3_venv) [niroshen@norn19a ansible]$
(py3_venv) [niroshen@norn19a ansible]$
(py3_venv) [niroshen@norn19a ansible]$ unset NORNIR_INVENTORY_TRANSFORM_FUNCTION
(py3_venv) [niroshen@norn19a ansible]$ printenv | grep NORNIR
NORNIR_PASSWORD=88newclass
(py3_venv) [niroshen@norn19a ansible]$
(py3_venv) [niroshen@norn19a ansible]$
(py3_venv) [niroshen@norn19a ansible]$
(py3_venv) [niroshen@norn19a ansible]$ python nornir_transform.py
{'extras': {'optional_args': {}}, 'hostname': 'nxos1.lasthop.io', 'port': 8443, 'username': 'pyclass', 'password': 'bogus', 'platform': 'nxos'}
(py3_venv) [niroshen@norn19a ansible]$ vi nornir_transform.py
(py3_venv) [niroshen@norn19a ansible]$
(py3_venv) [niroshen@norn19a ansible]$ cat nornir_transform.py
from nornir import InitNornir


def transform_ansible(host):
    if "nxos" == host.groups[0].name:
        napalm_params = host.get_connection_parameters("napalm")
        napalm_params.port = 8443
        host.connection_options["napalm"] = napalm_params


def main():
    nr = InitNornir(config_file="config.yaml")
#    napalm_params = nr.inventory.hosts["nxos1"].get_connection_parameters("napalm")

    # Transform functions are overly complicated in 3.X...just do it yourself
#   for host in nr.inventory.hosts.values():
#       transform_ansible(host)

    napalm_params = nr.inventory.hosts["nxos1"].get_connection_parameters("napalm")
    print(napalm_params.dict())


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a ansible]$
(py3_venv) [niroshen@norn19a ansible]$
(py3_venv) [niroshen@norn19a ansible]$ python nornir_transform.py
{'extras': {'optional_args': {}}, 'hostname': 'nxos1.lasthop.io', 'port': None, 'username': 'pyclass', 'password': 'bogus', 'platform': 'nxos'}
(py3_venv) [niroshen@norn19a ansible]$
(py3_venv) [niroshen@norn19a ansible]$
(py3_venv) [niroshen@norn19a ansible]$ vi nornir_transform.py
(py3_venv) [niroshen@norn19a ansible]$
(py3_venv) [niroshen@norn19a ansible]$
(py3_venv) [niroshen@norn19a ansible]$ cat nornir_transform.py
from nornir import InitNornir


def transform_ansible(host):
    if "nxos" == host.groups[0].name:
        napalm_params = host.get_connection_parameters("napalm")
        napalm_params.port = 8443
        host.connection_options["napalm"] = napalm_params


def main():
    nr = InitNornir(config_file="config.yaml")
    napalm_params = nr.inventory.hosts["nxos1"].get_connection_parameters("napalm")

    # Transform functions are overly complicated in 3.X...just do it yourself
    for host in nr.inventory.hosts.values():
        transform_ansible(host)

    napalm_params = nr.inventory.hosts["nxos1"].get_connection_parameters("napalm")
    print(napalm_params.dict())


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a ansible]$
(py3_venv) [niroshen@norn19a ansible]$
(py3_venv) [niroshen@norn19a ansible]$ python nornir_transform.py
{'extras': {'optional_args': {}}, 'hostname': 'nxos1.lasthop.io', 'port': 8443, 'username': 'pyclass', 'password': 'bogus', 'platform': 'nxos'}
(py3_venv) [niroshen@norn19a ansible]$ pwd
/home/niroshen/kirk-nor-notes/bonus1/transform_function/ansible
(py3_venv) [niroshen@norn19a ansible]$
(py3_venv) [niroshen@norn19a ansible]$
(py3_venv) [niroshen@norn19a ansible]$ vi ../../my_terminal_logs/transform_function.py

