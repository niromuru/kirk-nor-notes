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
Last login: Sat Dec 26 02:07:51 2026 from 62.56.17.140
(py3_venv) [niroshen@norn19a ~]$ cd kirk-nor-notes/
(py3_venv) [niroshen@norn19a kirk-nor-notes]$ ls
README.md  class1  class2  class3  class4  class5  collateral  git-notes  nornir_tutorial  requirements.txt
(py3_venv) [niroshen@norn19a kirk-nor-notes]$ cd class5
(py3_venv) [niroshen@norn19a class5]$ ls
additional_data  closing_conns  connection_options  generic_inventory_data  jinja2_config  jinja2_render
(py3_venv) [niroshen@norn19a class5]$ cd connection_options/
(py3_venv) [niroshen@norn19a connection_options]$ ls
config.yaml  conn_options.py  defaults.yaml  groups.yaml  hosts.yaml
(py3_venv) [niroshen@norn19a connection_options]$ cat hosts.yaml
---
arista4:
    hostname: arista4.lasthop.io
    groups:
      - eos
(py3_venv) [niroshen@norn19a connection_options]$ cat groups.yaml
---
eos:
  platform: eos
  port: 22
  connection_options:
    netmiko:
      platform: arista_eos
      # "insecure" user is not configured on Arista devices so testing fails
      # username: insecure
      # password: stillnotsecure
      extras:
        global_delay_factor: 2
        secret: verysecure
    napalm:
      port: 443
      extras:
        optional_args:
          transport: https
          eos_autoComplete: True
(py3_venv) [niroshen@norn19a connection_options]$ cat defaults.yaml
---
username: pyclass
password: bogus
(py3_venv) [niroshen@norn19a connection_options]$ vi conn_options.py
(py3_venv) [niroshen@norn19a connection_options]$ python conn_options.py
netmiko_send_command************************************************************
* arista4 ** changed : False ***************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
Address         Age (sec)  Hardware Addr   Interface
10.220.88.1       0:00:00  0024.c4e9.48ae  Vlan1, Ethernet1
10.220.88.20      1:34:19  c89c.1dea.0eb6  Vlan1, not learned
10.220.88.22      0:07:55  a093.5141.b780  Vlan1, not learned
10.220.88.23      1:19:55  502f.a8b1.6900  Vlan1, not learned
10.220.88.28      0:03:07  00aa.fc05.b513  Vlan1, Ethernet1
10.220.88.29      3:53:31  00af.fc9a.e49e  Vlan1, not learned
10.220.88.30      2:51:07  00ab.fcc0.f97c  Vlan1, not learned
10.220.88.37      1:19:55  0001.00ff.0001  Vlan1, not learned
10.220.88.38      2:46:19  0002.00ff.0001  Vlan1, not learned
^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
netmiko_send_command************************************************************
* arista4 ** changed : False ***************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
hostname arista4
^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_get**********************************************************************
* arista4 ** changed : False ***************************************************
vvvv napalm_get ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
{ 'interfaces': { 'Ethernet1': { 'description': '',
                                 'is_enabled': True,
                                 'is_up': True,
                                 'last_flapped': 1709134793.397777,
                                 'mac_address': '52:AA:CC:A1:A4:02',
                                 'mtu': 9214,
                                 'speed': 1000.0},
                  'Ethernet2': { 'description': '',
                                 'is_enabled': True,
                                 'is_up': True,
                                 'last_flapped': 1709134793.3197238,
                                 'mac_address': '00:AC:FC:88:E6:30',
                                 'mtu': 9214,
                                 'speed': 1000.0},
                  'Ethernet3': { 'description': '',
                                 'is_enabled': True,
                                 'is_up': True,
                                 'last_flapped': 1709134793.3526235,
                                 'mac_address': '00:AC:FC:88:E6:31',
                                 'mtu': 9214,
                                 'speed': 1000.0},
                  'Ethernet4': { 'description': '',
                                 'is_enabled': True,
                                 'is_up': True,
                                 'last_flapped': 1709134793.7171295,
                                 'mac_address': '00:AC:FC:88:E6:32',
                                 'mtu': 9214,
                                 'speed': 1000.0},
                  'Ethernet5': { 'description': '',
                                 'is_enabled': True,
                                 'is_up': True,
                                 'last_flapped': 1709134793.8013778,
                                 'mac_address': '00:AC:FC:88:E6:33',
                                 'mtu': 9214,
                                 'speed': 1000.0},
                  'Ethernet6': { 'description': '',
                                 'is_enabled': True,
                                 'is_up': True,
                                 'last_flapped': 1709134793.5186296,
                                 'mac_address': '00:AC:FC:88:E6:34',
                                 'mtu': 9214,
                                 'speed': 1000.0},
                  'Ethernet7': { 'description': '',
                                 'is_enabled': True,
                                 'is_up': True,
                                 'last_flapped': 1709134793.6665509,
                                 'mac_address': '00:AC:FC:88:E6:35',
                                 'mtu': 9214,
                                 'speed': 1000.0},
                  'Management1': { 'description': '',
                                   'is_enabled': False,
                                   'is_up': False,
                                   'last_flapped': 1709134784.3300242,
                                   'mac_address': '52:AA:CC:A1:A4:01',
                                   'mtu': 1500,
                                   'speed': 1000.0},
                  'Vlan1': { 'description': '',
                             'is_enabled': True,
                             'is_up': True,
                             'last_flapped': 1709134793.8677235,
                             'mac_address': '00:AC:FC:59:97:F2',
                             'mtu': 1500,
                             'speed': 0.0}}}
^^^^ END napalm_get ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(py3_venv) [niroshen@norn19a connection_options]$ cat groups.yaml
---
eos:
  platform: eos
  port: 22
  connection_options:
    netmiko:
      platform: arista_eos
      # "insecure" user is not configured on Arista devices so testing fails
      # username: insecure
      # password: stillnotsecure
      extras:
        global_delay_factor: 2
        secret: verysecure
    napalm:
      port: 443
      extras:
        optional_args:
          transport: https
          eos_autoComplete: True
(py3_venv) [niroshen@norn19a connection_options]$ vi groups.yaml
(py3_venv) [niroshen@norn19a connection_options]$
(py3_venv) [niroshen@norn19a connection_options]$
(py3_venv) [niroshen@norn19a connection_options]$ python conn_options.py
Host 'arista4': task 'netmiko_send_command' failed with traceback:
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1651, in auth_password
    return self.auth_interactive(username, handler)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1756, in auth_interactive
    return self.auth_handler.wait_for_response(my_event)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/auth_handler.py", line 263, in wait_for_response
    raise e
paramiko.ssh_exception.AuthenticationException: Authentication failed.

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1139, in establish_connection
    self.remote_conn_pre.connect(**ssh_connect_params)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 483, in connect
    self._auth(
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 814, in _auth
    raise saved_exception
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 801, in _auth
    self._transport.auth_password(username, password)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1654, in auth_password
    raise e
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1632, in auth_password
    return self.auth_handler.wait_for_response(my_event)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/auth_handler.py", line 263, in wait_for_response
    raise e
paramiko.ssh_exception.BadAuthenticationType: Bad authentication type; allowed types: ['publickey', 'keyboard-interactive']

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

Device settings: arista_eos arista4.lasthop.io:22


Bad authentication type; allowed types: ['publickey', 'keyboard-interactive']

netmiko_send_command************************************************************
* arista4 ** changed : False ***************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv ERROR
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1651, in auth_password
    return self.auth_interactive(username, handler)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1756, in auth_interactive
    return self.auth_handler.wait_for_response(my_event)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/auth_handler.py", line 263, in wait_for_response
    raise e
paramiko.ssh_exception.AuthenticationException: Authentication failed.

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1139, in establish_connection
    self.remote_conn_pre.connect(**ssh_connect_params)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 483, in connect
    self._auth(
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 814, in _auth
    raise saved_exception
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 801, in _auth
    self._transport.auth_password(username, password)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1654, in auth_password
    raise e
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1632, in auth_password
    return self.auth_handler.wait_for_response(my_event)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/auth_handler.py", line 263, in wait_for_response
    raise e
paramiko.ssh_exception.BadAuthenticationType: Bad authentication type; allowed types: ['publickey', 'keyboard-interactive']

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

Device settings: arista_eos arista4.lasthop.io:22


Bad authentication type; allowed types: ['publickey', 'keyboard-interactive']

^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Task 'netmiko_send_command' has not been run – 0 hosts selected
netmiko_send_command************************************************************
Task 'napalm_get' has not been run – 0 hosts selected
napalm_get**********************************************************************
(py3_venv) [niroshen@norn19a connection_options]$ vi conn_options.py
(py3_venv) [niroshen@norn19a connection_options]$ python conn_options.py
Host 'arista4': task 'netmiko_send_command' failed with traceback:
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1651, in auth_password
    return self.auth_interactive(username, handler)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1756, in auth_interactive
    return self.auth_handler.wait_for_response(my_event)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/auth_handler.py", line 263, in wait_for_response
    raise e
paramiko.ssh_exception.AuthenticationException: Authentication failed.

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1139, in establish_connection
    self.remote_conn_pre.connect(**ssh_connect_params)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 483, in connect
    self._auth(
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 814, in _auth
    raise saved_exception
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 801, in _auth
    self._transport.auth_password(username, password)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1654, in auth_password
    raise e
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1632, in auth_password
    return self.auth_handler.wait_for_response(my_event)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/auth_handler.py", line 263, in wait_for_response
    raise e
paramiko.ssh_exception.BadAuthenticationType: Bad authentication type; allowed types: ['publickey', 'keyboard-interactive']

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

Device settings: arista_eos arista4.lasthop.io:22


Bad authentication type; allowed types: ['publickey', 'keyboard-interactive']

netmiko_send_command************************************************************
* arista4 ** changed : False ***************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv ERROR
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1651, in auth_password
    return self.auth_interactive(username, handler)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1756, in auth_interactive
    return self.auth_handler.wait_for_response(my_event)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/auth_handler.py", line 263, in wait_for_response
    raise e
paramiko.ssh_exception.AuthenticationException: Authentication failed.

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1139, in establish_connection
    self.remote_conn_pre.connect(**ssh_connect_params)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 483, in connect
    self._auth(
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 814, in _auth
    raise saved_exception
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 801, in _auth
    self._transport.auth_password(username, password)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1654, in auth_password
    raise e
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1632, in auth_password
    return self.auth_handler.wait_for_response(my_event)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/auth_handler.py", line 263, in wait_for_response
    raise e
paramiko.ssh_exception.BadAuthenticationType: Bad authentication type; allowed types: ['publickey', 'keyboard-interactive']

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

Device settings: arista_eos arista4.lasthop.io:22


Bad authentication type; allowed types: ['publickey', 'keyboard-interactive']

^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Host 'arista4': task 'netmiko_send_command' failed with traceback:
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1651, in auth_password
    return self.auth_interactive(username, handler)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1756, in auth_interactive
    return self.auth_handler.wait_for_response(my_event)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/auth_handler.py", line 263, in wait_for_response
    raise e
paramiko.ssh_exception.AuthenticationException: Authentication failed.

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1139, in establish_connection
    self.remote_conn_pre.connect(**ssh_connect_params)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 483, in connect
    self._auth(
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 814, in _auth
    raise saved_exception
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 801, in _auth
    self._transport.auth_password(username, password)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1654, in auth_password
    raise e
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1632, in auth_password
    return self.auth_handler.wait_for_response(my_event)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/auth_handler.py", line 263, in wait_for_response
    raise e
paramiko.ssh_exception.BadAuthenticationType: Bad authentication type; allowed types: ['publickey', 'keyboard-interactive']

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

Device settings: arista_eos arista4.lasthop.io:22


Bad authentication type; allowed types: ['publickey', 'keyboard-interactive']

netmiko_send_command************************************************************
* arista4 ** changed : False ***************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv ERROR
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1651, in auth_password
    return self.auth_interactive(username, handler)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1756, in auth_interactive
    return self.auth_handler.wait_for_response(my_event)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/auth_handler.py", line 263, in wait_for_response
    raise e
paramiko.ssh_exception.AuthenticationException: Authentication failed.

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/netmiko/base_connection.py", line 1139, in establish_connection
    self.remote_conn_pre.connect(**ssh_connect_params)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 483, in connect
    self._auth(
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 814, in _auth
    raise saved_exception
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/client.py", line 801, in _auth
    self._transport.auth_password(username, password)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1654, in auth_password
    raise e
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/transport.py", line 1632, in auth_password
    return self.auth_handler.wait_for_response(my_event)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/paramiko/auth_handler.py", line 263, in wait_for_response
    raise e
paramiko.ssh_exception.BadAuthenticationType: Bad authentication type; allowed types: ['publickey', 'keyboard-interactive']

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

Device settings: arista_eos arista4.lasthop.io:22


Bad authentication type; allowed types: ['publickey', 'keyboard-interactive']

^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_get**********************************************************************
* arista4 ** changed : False ***************************************************
vvvv napalm_get ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
{ 'interfaces': { 'Ethernet1': { 'description': '',
                                 'is_enabled': True,
                                 'is_up': True,
                                 'last_flapped': 1709134793.397777,
                                 'mac_address': '52:AA:CC:A1:A4:02',
                                 'mtu': 9214,
                                 'speed': 1000.0},
                  'Ethernet2': { 'description': '',
                                 'is_enabled': True,
                                 'is_up': True,
                                 'last_flapped': 1709134793.319722,
                                 'mac_address': '00:AC:FC:88:E6:30',
                                 'mtu': 9214,
                                 'speed': 1000.0},
                  'Ethernet3': { 'description': '',
                                 'is_enabled': True,
                                 'is_up': True,
                                 'last_flapped': 1709134793.3526223,
                                 'mac_address': '00:AC:FC:88:E6:31',
                                 'mtu': 9214,
                                 'speed': 1000.0},
                  'Ethernet4': { 'description': '',
                                 'is_enabled': True,
                                 'is_up': True,
                                 'last_flapped': 1709134793.7171285,
                                 'mac_address': '00:AC:FC:88:E6:32',
                                 'mtu': 9214,
                                 'speed': 1000.0},
                  'Ethernet5': { 'description': '',
                                 'is_enabled': True,
                                 'is_up': True,
                                 'last_flapped': 1709134793.801377,
                                 'mac_address': '00:AC:FC:88:E6:33',
                                 'mtu': 9214,
                                 'speed': 1000.0},
                  'Ethernet6': { 'description': '',
                                 'is_enabled': True,
                                 'is_up': True,
                                 'last_flapped': 1709134793.5186284,
                                 'mac_address': '00:AC:FC:88:E6:34',
                                 'mtu': 9214,
                                 'speed': 1000.0},
                  'Ethernet7': { 'description': '',
                                 'is_enabled': True,
                                 'is_up': True,
                                 'last_flapped': 1709134793.66655,
                                 'mac_address': '00:AC:FC:88:E6:35',
                                 'mtu': 9214,
                                 'speed': 1000.0},
                  'Management1': { 'description': '',
                                   'is_enabled': False,
                                   'is_up': False,
                                   'last_flapped': 1709134784.3300238,
                                   'mac_address': '52:AA:CC:A1:A4:01',
                                   'mtu': 1500,
                                   'speed': 1000.0},
                  'Vlan1': { 'description': '',
                             'is_enabled': True,
                             'is_up': True,
                             'last_flapped': 1709134793.867715,
                             'mac_address': '00:AC:FC:59:97:F2',
                             'mtu': 1500,
                             'speed': 0.0}}}
^^^^ END napalm_get ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(py3_venv) [niroshen@norn19a connection_options]$
(py3_venv) [niroshen@norn19a connection_options]$
(py3_venv) [niroshen@norn19a connection_options]$
(py3_venv) [niroshen@norn19a connection_options]$
(py3_venv) [niroshen@norn19a connection_options]$ vi groups.yaml
(py3_venv) [niroshen@norn19a connection_options]$ python conn_options.py
netmiko_send_command************************************************************
* arista4 ** changed : False ***************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
Address         Age (sec)  Hardware Addr   Interface
10.220.88.1       0:00:00  0024.c4e9.48ae  Vlan1, Ethernet1
10.220.88.20      1:39:08  c89c.1dea.0eb6  Vlan1, not learned
10.220.88.22      0:12:44  a093.5141.b780  Vlan1, not learned
10.220.88.23      1:24:44  502f.a8b1.6900  Vlan1, not learned
10.220.88.28      0:07:56  00aa.fc05.b513  Vlan1, not learned
10.220.88.29      0:03:08  00af.fc9a.e49e  Vlan1, Ethernet1
10.220.88.30      2:55:56  00ab.fcc0.f97c  Vlan1, not learned
10.220.88.37      1:24:44  0001.00ff.0001  Vlan1, not learned
10.220.88.38      2:51:08  0002.00ff.0001  Vlan1, not learned
^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
netmiko_send_command************************************************************
* arista4 ** changed : False ***************************************************
vvvv netmiko_send_command ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
hostname arista4
^^^^ END netmiko_send_command ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
napalm_get**********************************************************************
* arista4 ** changed : False ***************************************************
vvvv napalm_get ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
{ 'interfaces': { 'Ethernet1': { 'description': '',
                                 'is_enabled': True,
                                 'is_up': True,
                                 'last_flapped': 1709134793.3977766,
                                 'mac_address': '52:AA:CC:A1:A4:02',
                                 'mtu': 9214,
                                 'speed': 1000.0},
                  'Ethernet2': { 'description': '',
                                 'is_enabled': True,
                                 'is_up': True,
                                 'last_flapped': 1709134793.3197231,
                                 'mac_address': '00:AC:FC:88:E6:30',
                                 'mtu': 9214,
                                 'speed': 1000.0},
                  'Ethernet3': { 'description': '',
                                 'is_enabled': True,
                                 'is_up': True,
                                 'last_flapped': 1709134793.352611,
                                 'mac_address': '00:AC:FC:88:E6:31',
                                 'mtu': 9214,
                                 'speed': 1000.0},
                  'Ethernet4': { 'description': '',
                                 'is_enabled': True,
                                 'is_up': True,
                                 'last_flapped': 1709134793.7171292,
                                 'mac_address': '00:AC:FC:88:E6:32',
                                 'mtu': 9214,
                                 'speed': 1000.0},
                  'Ethernet5': { 'description': '',
                                 'is_enabled': True,
                                 'is_up': True,
                                 'last_flapped': 1709134793.801377,
                                 'mac_address': '00:AC:FC:88:E6:33',
                                 'mtu': 9214,
                                 'speed': 1000.0},
                  'Ethernet6': { 'description': '',
                                 'is_enabled': True,
                                 'is_up': True,
                                 'last_flapped': 1709134793.5186288,
                                 'mac_address': '00:AC:FC:88:E6:34',
                                 'mtu': 9214,
                                 'speed': 1000.0},
                  'Ethernet7': { 'description': '',
                                 'is_enabled': True,
                                 'is_up': True,
                                 'last_flapped': 1709134793.6665325,
                                 'mac_address': '00:AC:FC:88:E6:35',
                                 'mtu': 9214,
                                 'speed': 1000.0},
                  'Management1': { 'description': '',
                                   'is_enabled': False,
                                   'is_up': False,
                                   'last_flapped': 1709134784.3300233,
                                   'mac_address': '52:AA:CC:A1:A4:01',
                                   'mtu': 1500,
                                   'speed': 1000.0},
                  'Vlan1': { 'description': '',
                             'is_enabled': True,
                             'is_up': True,
                             'last_flapped': 1709134793.8677206,
                             'mac_address': '00:AC:FC:59:97:F2',
                             'mtu': 1500,
                             'speed': 0.0}}}
^^^^ END napalm_get ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(py3_venv) [niroshen@norn19a connection_options]$
(py3_venv) [niroshen@norn19a connection_options]$
(py3_venv) [niroshen@norn19a connection_options]$
(py3_venv) [niroshen@norn19a connection_options]$
(py3_venv) [niroshen@norn19a connection_options]$

