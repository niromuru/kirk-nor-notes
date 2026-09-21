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
Last login: Mon Sep  7 11:24:49 2026 from 80.177.207.80
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$ cd kirk-nor-notes/class2/failed_tasks/
(py3_venv) [niroshen@norn19a failed_tasks]$ ls
config.yaml  groups.yaml  hosts.yaml  nornir.log  raise_on_err.py
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$ cat config.yaml
---
core:
  raise_on_error: False

(py3_venv) [niroshen@norn19a failed_tasks]$ cat groups.yaml
---
cisco:
  platform: cisco_ios
  username: pyclass
  password: bogus
(py3_venv) [niroshen@norn19a failed_tasks]$ cat hosts.yaml
---
cisco1:
  hostname: cisco1.lasthop.io
  password: notarealpassword
  groups:
    - cisco
cisco2:
  hostname: cisco2.lasthop.io
  groups:
    - cisco
cisco3:
  hostname: cisco3.lasthop.io
  groups:
    - cisco
cisco4:
  hostname: cisco4.lasthop.io
  groups:
    - cisco


(py3_venv) [niroshen@norn19a failed_tasks]$ ls
config.yaml  groups.yaml  hosts.yaml  nornir.log  raise_on_err.py
(py3_venv) [niroshen@norn19a failed_tasks]$ cat raise_on_err.py
import os
import pdbr  # noqa
from nornir import InitNornir
from nornir_netmiko import netmiko_send_command
from nornir_utils.plugins.functions import print_result


def main():
    nr = InitNornir(config_file="config.yaml")
    # Code so automated tests will run properly
    nr.inventory.groups["cisco"].password = os.environ["NORNIR_PASSWORD"]

    result = nr.run(task=netmiko_send_command, command_string="show run | i pid")
    print_result(result)
    # pdbr.set_trace()
#    result = nr.run(
#        task=netmiko_send_command,
#        # on_failed=True,
#        command_string="show run | i hostname",
#    )
#    print_result(result)


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a failed_tasks]$ 
(py3_venv) [niroshen@norn19a failed_tasks]$ vi raise_on_err.py
(py3_venv) [niroshen@norn19a failed_tasks]$ vi raise_on_err.py
(py3_venv) [niroshen@norn19a failed_tasks]$ vi raise_on_err.py
(py3_venv) [niroshen@norn19a failed_tasks]$ python
Python 3.11.16 (main, Aug 24 2026, 00:00:00) [GCC 11.5.0 20240719 (Red Hat 11.5.0-5)] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> import os
>>> import pdbr  # noqa
>>> from nornir import InitNornir
>>> from nornir_netmiko import netmiko_send_command
>>> from nornir_utils.plugins.functions import print_result
>>> nr = InitNornir(config_file="config.yaml")
>>> nr
<nornir.core.Nornir object at 0x7ff2ad186e90>
>>> dir(nr)
['__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__enter__', '__eq__', '__exit__', '__format__', '__ge__', '__getattribute__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', '__weakref__', '_clone_parameters', '_runner', 'close_connections', 'config', 'data', 'dict', 'filter', 'get_validators', 'inventory', 'processors', 'run', 'runner', 'validate', 'with_processors', 'with_runner']
>>> dir(nr.inventory)
['__class__', '__delattr__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__', '__len__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__slots__', '__str__', '__subclasshook__', 'children_of_group', 'defaults', 'dict', 'filter', 'groups', 'hosts', 'schema']
>>>
>>> result = nr.run()
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: Nornir.run() missing 1 required positional argument: 'task'
>>> nr = InitNornir(config_file="config.yaml")
>>> nr = InitNornir(config_file="config.yaml")
>>> dir(nr)
['__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__enter__', '__eq__', '__exit__', '__format__', '__ge__', '__getattribute__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', '__weakref__', '_clone_parameters', '_runner', 'close_connections', 'config', 'data', 'dict', 'filter', 'get_validators', 'inventory', 'processors', 'run', 'runner', 'validate', 'with_processors', 'with_runner']
>>> nr.inventory.groups["cisco"].password = os.environ["NORNIR_PASSWORD"]
>>> result = nr.run(task=netmiko_send_command, command_string="show run | i pid")
>>> dir (result)
['__class__', '__class_getitem__', '__contains__', '__delattr__', '__delitem__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getitem__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__ior__', '__iter__', '__le__', '__len__', '__lt__', '__module__', '__ne__', '__new__', '__or__', '__orig_bases__', '__reduce__', '__reduce_ex__', '__repr__', '__reversed__', '__ror__', '__setattr__', '__setitem__', '__sizeof__', '__str__', '__subclasshook__', '__weakref__', 'clear', 'copy', 'failed', 'failed_hosts', 'fromkeys', 'get', 'items', 'keys', 'name', 'pop', 'popitem', 'raise_on_error', 'setdefault', 'update', 'values']
>>> result.failed
True
>>> result.failed_hosts
{'cisco1': MultiResult: [Result: "netmiko_send_command"]}
>>> nr.data
<nornir.core.state.GlobalState object at 0x7ff2a3f65210>
>>> dir(nr.data)
['__class__', '__delattr__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__slots__', '__str__', '__subclasshook__', 'dict', 'dry_run', 'failed_hosts', 'recover_host', 'reset_failed_hosts']
>>> nr.data.failed_hosts
{'cisco1'}
>>>
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$ python
Python 3.11.16 (main, Aug 24 2026, 00:00:00) [GCC 11.5.0 20240719 (Red Hat 11.5.0-5)] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> import os
>>> import pdbr  # noqa
>>> from nornir import InitNornir
>>> from nornir_netmiko import netmiko_send_command
>>> from nornir_utils.plugins.functions import print_result
>>> nr = InitNornir(config_file="config.yaml")
>>> nr.data.failed_hosts
set()
>>>
>>>
>>>
>>>
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$ ls
config.yaml  groups.yaml  hosts.yaml  nornir.log  raise_on_err.py
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$ cat config.yaml
---
core:
  raise_on_error: False

(py3_venv) [niroshen@norn19a failed_tasks]$ cat hosts.yaml
---
cisco1:
  hostname: cisco1.lasthop.io
  password: notarealpassword
  groups:
    - cisco
cisco2:
  hostname: cisco2.lasthop.io
  groups:
    - cisco
cisco3:
  hostname: cisco3.lasthop.io
  groups:
    - cisco
cisco4:
  hostname: cisco4.lasthop.io
  groups:
    - cisco
(py3_venv) [niroshen@norn19a failed_tasks]$ cat groups.yaml
---
cisco:
  platform: cisco_ios
  username: pyclass
  password: bogus
(py3_venv) [niroshen@norn19a failed_tasks]$ cat raise_on_err.py
import os
import pdbr  # noqa
from nornir import InitNornir
from nornir_netmiko import netmiko_send_command
from nornir_utils.plugins.functions import print_result


def main():
    nr = InitNornir(config_file="config.yaml")
    # Code so automated tests will run properly
    nr.inventory.groups["cisco"].password = os.environ["NORNIR_PASSWORD"]

    result = nr.run(task=netmiko_send_command, command_string="show run | i pid")
    print_result(result)
    # pdbr.set_trace()
    result = nr.run(
        task=netmiko_send_command,
        # on_failed=True,
        command_string="show run | i hostname",
    )
    print_result(result)


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a failed_tasks]$ python raise_on_err.py
netmiko_send_command************************************************************
* cisco1 ** changed : False ****************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv ERROR
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1139, in establish_connection
    self.remote_conn_pre.connect(**ssh_connect_params)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 483, in connect
    self._auth(
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 814, in _auth
    raise saved_exception
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 801, in _auth
    self._transport.auth_password(username, password)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1632, in auth_password
    return self.auth_handler.wait_for_response(my_event)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/auth_handler.py", line 263, in wait_for_response
    raise e
paramiko.ssh_exception.AuthenticationException: Authentication failed.

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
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
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1176, in establish_connection
    raise NetmikoAuthenticationException(msg)
netmiko.exceptions.NetmikoAuthenticationException: Authentication to device failed.

Common causes of this problem are:
1. Invalid username and password
2. Incorrect SSH-key file
3. Connecting to the wrong device

Device settings: cisco_ios cisco1.lasthop.io:22


Authentication failed.

^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* cisco2 ** changed : False ****************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
license udi pid CISCO881-K9 sn FTX18298312
^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* cisco3 ** changed : False ****************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
license udi pid C1111-4P sn FGL222290LB
^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* cisco4 ** changed : False ****************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
license udi pid C1111-4P sn FGL223392W1
^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
netmiko_send_command************************************************************
* cisco2 ** changed : False ****************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
hostname cisco2
^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* cisco3 ** changed : False ****************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
hostname cisco3
^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* cisco4 ** changed : False ****************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
hostname cisco4
^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$ ### IN the above execution the script will execute 2nd task despite the error on cisco1 host. But the 2nd task was not attempted on the cisco1 host due to its failed host state.
(py3_venv) [niroshen@norn19a failed_tasks]$ 
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$ vi config.yaml
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$### setting raise_on_error: True
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$ cat config.yaml
---
core:
  raise_on_error: True

(py3_venv) [niroshen@norn19a failed_tasks]$ python raise_on_err.py
Traceback (most recent call last):
  File "/home/niroshen/kirk-nor-notes/class2/failed_tasks/raise_on_err.py", line 25, in <module>
    main()
  File "/home/niroshen/kirk-nor-notes/class2/failed_tasks/raise_on_err.py", line 13, in main
    result = nr.run(task=netmiko_send_command, command_string="show run | i pid")
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/__init__.py", line 154, in run
    result.raise_on_error()
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py", line 315, in raise_on_error
    raise NornirExecutionError(self)
nornir.core.exceptions.NornirExecutionError:
########################################
# cisco1 (failed)
########################################
**** netmiko_send_command
Authentication to device failed.

Common causes of this problem are:
1. Invalid username and password
2. Incorrect SSH-key file
3. Connecting to the wrong device

Device settings: cisco_ios cisco1.lasthop.io:22


Authentication failed.
########################################
# cisco2 (succeeded)
########################################
**** netmiko_send_command
license udi pid CISCO881-K9 sn FTX18298312
########################################
# cisco3 (succeeded)
########################################
**** netmiko_send_command
license udi pid C1111-4P sn FGL222290LB
########################################
# cisco4 (succeeded)
########################################
**** netmiko_send_command
license udi pid C1111-4P sn FGL223392W1

(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$ 
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$ 
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$ vi raise_on_err.py
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$### setting the "on failed" to True
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$ python raise_on_err.py
Traceback (most recent call last):
  File "/home/niroshen/kirk-nor-notes/class2/failed_tasks/raise_on_err.py", line 25, in <module>
    main()
  File "/home/niroshen/kirk-nor-notes/class2/failed_tasks/raise_on_err.py", line 13, in main
    result = nr.run(task=netmiko_send_command, command_string="show run | i pid")
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/__init__.py", line 154, in run
    result.raise_on_error()
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py", line 315, in raise_on_error
    raise NornirExecutionError(self)
nornir.core.exceptions.NornirExecutionError:
########################################
# cisco1 (failed)
########################################
**** netmiko_send_command
Authentication to device failed.

Common causes of this problem are:
1. Invalid username and password
2. Incorrect SSH-key file
3. Connecting to the wrong device

Device settings: cisco_ios cisco1.lasthop.io:22


Authentication failed.
########################################
# cisco2 (succeeded)
########################################
**** netmiko_send_command
license udi pid CISCO881-K9 sn FTX18298312
########################################
# cisco3 (succeeded)
########################################
**** netmiko_send_command
license udi pid C1111-4P sn FGL222290LB
########################################
# cisco4 (succeeded)
########################################
**** netmiko_send_command
license udi pid C1111-4P sn FGL223392W1

(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$ ### still doesn't execute the 2nd task due to the "raise on error" set to True
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$ cat config.yaml
---
core:
  raise_on_error: True

(py3_venv) [niroshen@norn19a failed_tasks]$ vi config.yaml
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$### setting the raise_on_error:  to False
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$ python raise_on_err.py
netmiko_send_command************************************************************
* cisco1 ** changed : False ****************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv ERROR
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1139, in establish_connection
    self.remote_conn_pre.connect(**ssh_connect_params)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 483, in connect
    self._auth(
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 814, in _auth
    raise saved_exception
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 801, in _auth
    self._transport.auth_password(username, password)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1632, in auth_password
    return self.auth_handler.wait_for_response(my_event)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/auth_handler.py", line 263, in wait_for_response
    raise e
paramiko.ssh_exception.AuthenticationException: Authentication failed.

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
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
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1176, in establish_connection
    raise NetmikoAuthenticationException(msg)
netmiko.exceptions.NetmikoAuthenticationException: Authentication to device failed.

Common causes of this problem are:
1. Invalid username and password
2. Incorrect SSH-key file
3. Connecting to the wrong device

Device settings: cisco_ios cisco1.lasthop.io:22


Authentication failed.

^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* cisco2 ** changed : False ****************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
license udi pid CISCO881-K9 sn FTX18298312
^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* cisco3 ** changed : False ****************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
license udi pid C1111-4P sn FGL222290LB
^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* cisco4 ** changed : False ****************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
license udi pid C1111-4P sn FGL223392W1
^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
netmiko_send_command************************************************************
* cisco1 ** changed : False ****************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv ERROR
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1139, in establish_connection
    self.remote_conn_pre.connect(**ssh_connect_params)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 483, in connect
    self._auth(
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 814, in _auth
    raise saved_exception
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 801, in _auth
    self._transport.auth_password(username, password)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1632, in auth_password
    return self.auth_handler.wait_for_response(my_event)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/auth_handler.py", line 263, in wait_for_response
    raise e
paramiko.ssh_exception.AuthenticationException: Authentication failed.

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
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
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1176, in establish_connection
    raise NetmikoAuthenticationException(msg)
netmiko.exceptions.NetmikoAuthenticationException: Authentication to device failed.

Common causes of this problem are:
1. Invalid username and password
2. Incorrect SSH-key file
3. Connecting to the wrong device

Device settings: cisco_ios cisco1.lasthop.io:22


Authentication failed.

^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* cisco2 ** changed : False ****************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
hostname cisco2
^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* cisco3 ** changed : False ****************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
hostname cisco3
^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* cisco4 ** changed : False ****************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
hostname cisco4
^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$ ### now we can see task 2 is executed and it was attempted on the failed node as well.
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$ ### to view the nornir log do below
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$
(py3_venv) [niroshen@norn19a failed_tasks]$ ls
config.yaml  groups.yaml  hosts.yaml  nornir.log  raise_on_err.py
(py3_venv) [niroshen@norn19a failed_tasks]$ cat nornir.log
2026-09-07 11:59:55,905 -  nornir.core -     INFO -        run() - Running task 'netmiko_send_command' with args {'command_string': 'show run | i pid'} on 4 hosts
2026-09-07 11:59:58,845 - nornir.core.task -    ERROR -      start() - Host 'cisco1': task 'netmiko_send_command' failed with traceback:
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1139, in establish_connection
    self.remote_conn_pre.connect(**ssh_connect_params)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 483, in connect
    self._auth(
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 814, in _auth
    raise saved_exception
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 801, in _auth
    self._transport.auth_password(username, password)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1632, in auth_password
    return self.auth_handler.wait_for_response(my_event)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/auth_handler.py", line 263, in wait_for_response
    raise e
paramiko.ssh_exception.AuthenticationException: Authentication failed.

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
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
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1176, in establish_connection
    raise NetmikoAuthenticationException(msg)
netmiko.exceptions.NetmikoAuthenticationException: Authentication to device failed.

Common causes of this problem are:
1. Invalid username and password
2. Incorrect SSH-key file
3. Connecting to the wrong device

Device settings: cisco_ios cisco1.lasthop.io:22


Authentication failed.

2026-09-07 12:00:28,308 -  nornir.core -     INFO -        run() - Running task 'netmiko_send_command' with args {'command_string': 'show run | i pid'} on 4 hosts
2026-09-07 12:00:31,205 - nornir.core.task -    ERROR -      start() - Host 'cisco1': task 'netmiko_send_command' failed with traceback:
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1139, in establish_connection
    self.remote_conn_pre.connect(**ssh_connect_params)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 483, in connect
    self._auth(
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 814, in _auth
    raise saved_exception
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 801, in _auth
    self._transport.auth_password(username, password)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1632, in auth_password
    return self.auth_handler.wait_for_response(my_event)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/auth_handler.py", line 263, in wait_for_response
    raise e
paramiko.ssh_exception.AuthenticationException: Authentication failed.

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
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
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1176, in establish_connection
    raise NetmikoAuthenticationException(msg)
netmiko.exceptions.NetmikoAuthenticationException: Authentication to device failed.

Common causes of this problem are:
1. Invalid username and password
2. Incorrect SSH-key file
3. Connecting to the wrong device

Device settings: cisco_ios cisco1.lasthop.io:22


Authentication failed.

2026-09-07 12:01:01,747 -  nornir.core -     INFO -        run() - Running task 'netmiko_send_command' with args {'command_string': 'show run | i pid'} on 4 hosts
2026-09-07 12:01:04,674 - nornir.core.task -    ERROR -      start() - Host 'cisco1': task 'netmiko_send_command' failed with traceback:
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1139, in establish_connection
    self.remote_conn_pre.connect(**ssh_connect_params)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 483, in connect
    self._auth(
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 814, in _auth
    raise saved_exception
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 801, in _auth
    self._transport.auth_password(username, password)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1632, in auth_password
    return self.auth_handler.wait_for_response(my_event)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/auth_handler.py", line 263, in wait_for_response
    raise e
paramiko.ssh_exception.AuthenticationException: Authentication failed.

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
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
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1176, in establish_connection
    raise NetmikoAuthenticationException(msg)
netmiko.exceptions.NetmikoAuthenticationException: Authentication to device failed.

Common causes of this problem are:
1. Invalid username and password
2. Incorrect SSH-key file
3. Connecting to the wrong device

Device settings: cisco_ios cisco1.lasthop.io:22


Authentication failed.

2026-09-07 19:55:53,202 -  nornir.core -     INFO -        run() - Running task 'netmiko_send_command' with args {'command_string': 'show run | i pid'} on 4 hosts
2026-09-07 19:55:56,089 - nornir.core.task -    ERROR -      start() - Host 'cisco1': task 'netmiko_send_command' failed with traceback:
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1139, in establish_connection
    self.remote_conn_pre.connect(**ssh_connect_params)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 483, in connect
    self._auth(
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 814, in _auth
    raise saved_exception
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 801, in _auth
    self._transport.auth_password(username, password)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1632, in auth_password
    return self.auth_handler.wait_for_response(my_event)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/auth_handler.py", line 263, in wait_for_response
    raise e
paramiko.ssh_exception.AuthenticationException: Authentication failed.

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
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
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1176, in establish_connection
    raise NetmikoAuthenticationException(msg)
netmiko.exceptions.NetmikoAuthenticationException: Authentication to device failed.

Common causes of this problem are:
1. Invalid username and password
2. Incorrect SSH-key file
3. Connecting to the wrong device

Device settings: cisco_ios cisco1.lasthop.io:22


Authentication failed.

2026-09-07 20:10:47,808 -  nornir.core -     INFO -        run() - Running task 'netmiko_send_command' with args {'command_string': 'show run | i pid'} on 4 hosts
2026-09-07 20:10:50,496 - nornir.core.task -    ERROR -      start() - Host 'cisco1': task 'netmiko_send_command' failed with traceback:
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1139, in establish_connection
    self.remote_conn_pre.connect(**ssh_connect_params)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 483, in connect
    self._auth(
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 814, in _auth
    raise saved_exception
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 801, in _auth
    self._transport.auth_password(username, password)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1632, in auth_password
    return self.auth_handler.wait_for_response(my_event)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/auth_handler.py", line 263, in wait_for_response
    raise e
paramiko.ssh_exception.AuthenticationException: Authentication failed.

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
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
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1176, in establish_connection
    raise NetmikoAuthenticationException(msg)
netmiko.exceptions.NetmikoAuthenticationException: Authentication to device failed.

Common causes of this problem are:
1. Invalid username and password
2. Incorrect SSH-key file
3. Connecting to the wrong device

Device settings: cisco_ios cisco1.lasthop.io:22


Authentication failed.

2026-09-07 20:10:50,497 -  nornir.core -     INFO -        run() - Running task 'netmiko_send_command' with args {'command_string': 'show run | i hostname'} on 3 hosts
2026-09-07 20:12:01,460 -  nornir.core -     INFO -        run() - Running task 'netmiko_send_command' with args {'command_string': 'show run | i pid'} on 4 hosts
2026-09-07 20:12:04,163 - nornir.core.task -    ERROR -      start() - Host 'cisco1': task 'netmiko_send_command' failed with traceback:
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1139, in establish_connection
    self.remote_conn_pre.connect(**ssh_connect_params)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 483, in connect
    self._auth(
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 814, in _auth
    raise saved_exception
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 801, in _auth
    self._transport.auth_password(username, password)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1632, in auth_password
    return self.auth_handler.wait_for_response(my_event)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/auth_handler.py", line 263, in wait_for_response
    raise e
paramiko.ssh_exception.AuthenticationException: Authentication failed.

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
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
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1176, in establish_connection
    raise NetmikoAuthenticationException(msg)
netmiko.exceptions.NetmikoAuthenticationException: Authentication to device failed.

Common causes of this problem are:
1. Invalid username and password
2. Incorrect SSH-key file
3. Connecting to the wrong device

Device settings: cisco_ios cisco1.lasthop.io:22


Authentication failed.

2026-09-07 20:12:04,164 -  nornir.core -     INFO -        run() - Running task 'netmiko_send_command' with args {'command_string': 'show run | i hostname'} on 3 hosts
2026-09-07 20:12:39,737 -  nornir.core -     INFO -        run() - Running task 'netmiko_send_command' with args {'command_string': 'show run | i pid'} on 4 hosts
2026-09-07 20:12:42,624 - nornir.core.task -    ERROR -      start() - Host 'cisco1': task 'netmiko_send_command' failed with traceback:
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1139, in establish_connection
    self.remote_conn_pre.connect(**ssh_connect_params)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 483, in connect
    self._auth(
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 814, in _auth
    raise saved_exception
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 801, in _auth
    self._transport.auth_password(username, password)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1632, in auth_password
    return self.auth_handler.wait_for_response(my_event)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/auth_handler.py", line 263, in wait_for_response
    raise e
paramiko.ssh_exception.AuthenticationException: Authentication failed.

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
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
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1176, in establish_connection
    raise NetmikoAuthenticationException(msg)
netmiko.exceptions.NetmikoAuthenticationException: Authentication to device failed.

Common causes of this problem are:
1. Invalid username and password
2. Incorrect SSH-key file
3. Connecting to the wrong device

Device settings: cisco_ios cisco1.lasthop.io:22


Authentication failed.

2026-09-07 20:13:58,701 -  nornir.core -     INFO -        run() - Running task 'netmiko_send_command' with args {'command_string': 'show run | i pid'} on 4 hosts
2026-09-07 20:14:01,391 - nornir.core.task -    ERROR -      start() - Host 'cisco1': task 'netmiko_send_command' failed with traceback:
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1139, in establish_connection
    self.remote_conn_pre.connect(**ssh_connect_params)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 483, in connect
    self._auth(
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 814, in _auth
    raise saved_exception
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 801, in _auth
    self._transport.auth_password(username, password)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1632, in auth_password
    return self.auth_handler.wait_for_response(my_event)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/auth_handler.py", line 263, in wait_for_response
    raise e
paramiko.ssh_exception.AuthenticationException: Authentication failed.

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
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
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1176, in establish_connection
    raise NetmikoAuthenticationException(msg)
netmiko.exceptions.NetmikoAuthenticationException: Authentication to device failed.

Common causes of this problem are:
1. Invalid username and password
2. Incorrect SSH-key file
3. Connecting to the wrong device

Device settings: cisco_ios cisco1.lasthop.io:22


Authentication failed.

2026-09-07 20:15:43,221 -  nornir.core -     INFO -        run() - Running task 'netmiko_send_command' with args {'command_string': 'show run | i pid'} on 4 hosts
2026-09-07 20:15:45,922 - nornir.core.task -    ERROR -      start() - Host 'cisco1': task 'netmiko_send_command' failed with traceback:
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1139, in establish_connection
    self.remote_conn_pre.connect(**ssh_connect_params)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 483, in connect
    self._auth(
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 814, in _auth
    raise saved_exception
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 801, in _auth
    self._transport.auth_password(username, password)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1632, in auth_password
    return self.auth_handler.wait_for_response(my_event)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/auth_handler.py", line 263, in wait_for_response
    raise e
paramiko.ssh_exception.AuthenticationException: Authentication failed.

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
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
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1176, in establish_connection
    raise NetmikoAuthenticationException(msg)
netmiko.exceptions.NetmikoAuthenticationException: Authentication to device failed.

Common causes of this problem are:
1. Invalid username and password
2. Incorrect SSH-key file
3. Connecting to the wrong device

Device settings: cisco_ios cisco1.lasthop.io:22


Authentication failed.

2026-09-07 20:15:45,923 -  nornir.core -     INFO -        run() - Running task 'netmiko_send_command' with args {'command_string': 'show run | i hostname'} on 4 hosts
2026-09-07 20:15:48,621 - nornir.core.task -    ERROR -      start() - Host 'cisco1': task 'netmiko_send_command' failed with traceback:
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1139, in establish_connection
    self.remote_conn_pre.connect(**ssh_connect_params)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 483, in connect
    self._auth(
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 814, in _auth
    raise saved_exception
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 801, in _auth
    self._transport.auth_password(username, password)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1632, in auth_password
    return self.auth_handler.wait_for_response(my_event)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/auth_handler.py", line 263, in wait_for_response
    raise e
paramiko.ssh_exception.AuthenticationException: Authentication failed.

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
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
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1176, in establish_connection
    raise NetmikoAuthenticationException(msg)
netmiko.exceptions.NetmikoAuthenticationException: Authentication to device failed.

Common causes of this problem are:
1. Invalid username and password
2. Incorrect SSH-key file
3. Connecting to the wrong device

Device settings: cisco_ios cisco1.lasthop.io:22


Authentication failed.

(py3_venv) [niroshen@norn19a failed_tasks]$
