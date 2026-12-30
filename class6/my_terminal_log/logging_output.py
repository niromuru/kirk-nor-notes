
(py3_venv) [niroshen@norn19a environment_variables]$ cd ..
(py3_venv) [niroshen@norn19a class6]$ cd logging/
(py3_venv) [niroshen@norn19a logging]$ ls
config.yaml  test_errors.py  test_logging.py  test_logging2.py
(py3_venv) [niroshen@norn19a logging]$ vi test_logging.py
(py3_venv) [niroshen@norn19a logging]$ python test_logging.py
(py3_venv) [niroshen@norn19a logging]$ ls
config.yaml  output.txt  test_errors.py  test_logging.py  test_logging2.py
(py3_venv) [niroshen@norn19a logging]$ cat config.yaml
logging:
  enabled: True
  level: INFO
  log_file: output.txt
  to_console: False
inventory:
  plugin: SimpleInventory
  options:
    host_file: "~/nornir_inventory/hosts.yaml"
    group_file: "~/nornir_inventory/groups.yaml"
    defaults_file: "~/nornir_inventory/defaults.yaml"
(py3_venv) [niroshen@norn19a logging]$ cat output.txt
2026-12-30 02:01:51,337 -       nornir -     INFO -   <module>() - Test message
2026-12-30 02:01:51,337 -       nornir -     INFO -   <module>() - Test message
2026-12-30 02:01:51,338 -       nornir -     INFO -   <module>() - Test message
2026-12-30 02:01:51,338 -       nornir -     INFO -   <module>() - Test message
2026-12-30 02:01:51,338 -       nornir - CRITICAL -   <module>() - Super critical
2026-12-30 02:01:51,338 -       nornir -    ERROR -   <module>() - Super error
2026-12-30 02:01:51,338 -       nornir -    DEBUG -   <module>() - Hello!!!
2026-12-30 02:01:51,338 -       nornir -  WARNING -   <module>() - Foo
(py3_venv) [niroshen@norn19a logging]$ pip list
Package                      Version
---------------------------- ----------
aiofiles                     25.1.0
aiohappyeyeballs             2.7.1
aiohttp                      3.14.3
aiohttp-swagger              1.0.16
aiosignal                    1.4.0
annotated-types              0.8.0
ansible                      11.11.0
ansible-compat               26.8.0
ansible-core                 2.18.10
ansible-lint                 26.8.0
ansible-pylibssh             1.4.0
astroid                      4.0.4
asttokens                    3.0.2
async-lru                    2.3.0
attrs                        26.1.0
backcall                     0.2.0
bcrypt                       5.0.0
black                        26.5.1
bracex                       3.0.1
cachetools                   7.1.7
certifi                      2026.7.22
cffi                         2.1.1
chardet                      4.0.0
charset-normalizer           3.5.1
ciscoconfparse               1.5.46
click                        8.4.2
colorama                     0.4.6
cryptography                 50.0.1
decorator                    5.3.1
dict2xml                     1.7.8
dill                         0.4.1
distlib                      0.4.3
distro                       1.9.0
dnspython                    2.8.0
et_xmlfile                   2.0.0
executing                    2.2.1
f5-icontrol-rest             1.3.13
filelock                     3.32.4
flake8                       7.3.0
frozenlist                   1.8.0
future                       1.0.0
genie                        23.10
genie.libs.clean             23.10
genie.libs.conf              23.10
genie.libs.filetransferutils 23.10
genie.libs.health            23.10
genie.libs.ops               23.10
genie.libs.parser            23.10
genie.libs.sdk               23.10
gitdb                        4.0.12
GitPython                    3.1.60
grpcio                       1.83.0
idna                         3.19
importlib_metadata           9.0.0
iniconfig                    2.3.0
invoke                       3.0.3
ipdb                         0.13.13
ipython                      7.31.1
ipython_pygments_lexers      1.1.1
isort                        8.0.1
jedi                         0.20.0
Jinja2                       3.1.6
jsonpickle                   4.1.2
jsonrpclib                   0.2.1
jsonschema                   4.26.0
jsonschema-specifications    2025.9.1
junit-xml                    1.9
junos-eznc                   2.8.2
loguru                       0.7.3
lxml                         6.1.2
markdown-it-py               4.2.0
MarkupSafe                   3.0.3
matplotlib-inline            0.2.2
mccabe                       0.7.0
mdurl                        0.1.2
multidict                    6.7.1
mypy_extensions              1.1.0
napalm                       5.2.0
ncclient                     0.7.0
netaddr                      1.3.0
netmiko                      4.7.0
netutils                     1.18.0
nornir                       3.6.0
nornir-ansible               2023.12.28
nornir_jinja2                1.0.0
nornir_napalm                0.6.0
nornir-netbox                0.3.0
nornir-netmiko               1.0.1
nornir-utils                 0.3.0
ntc_templates                9.2.0
nxapi-plumbing               0.5.2
openpyxl                     3.1.5
packaging                    26.3
paramiko                     4.0.0
parso                        0.8.7
passlib                      1.7.4
pathspec                     1.1.1
pdbr                         0.9.8
pep8                         1.7.1
pexpect                      4.9.0
pickleshare                  0.7.5
pip                          26.2.1
platformdirs                 4.11.4
pluggy                       1.6.0
ply                          3.11
prettytable                  3.18.0
prompt_toolkit               3.0.53
propcache                    0.5.2
protobuf                     7.36.0
psutil                       7.2.2
ptyprocess                   0.7.0
pure_eval                    0.2.3
pyasn1                       0.4.8
pyats                        23.10
pyats.aereport               23.10
pyats.aetest                 23.10
pyats.async                  23.10
pyats.connections            23.10
pyats.datastructures         23.10
pyats.easypy                 23.10
pyats.kleenex                23.10
pyats.log                    23.10
pyats.reporter               23.10
pyats.results                23.10
pyats.tcl                    23.10
pyats.topology               23.10
pyats.utils                  23.10
pycodestyle                  2.14.0
pycparser                    3.0
pydantic                     2.13.4
pydantic_core                2.46.4
pydocstyle                   6.3.0
pyeapi                       1.0.4
pyflakes                     3.4.0
pyftpdlib                    2.2.0
pygal                        3.1.3
Pygments                     2.21.0
pylama                       8.4.1
pylint                       4.0.7
PyNaCl                       1.6.2
pynetbox                     7.8.0
pyparsing                    3.3.2
pyproject-api                1.11.0
pyserial                     3.5
pysmi-lextudio               1.4.3
pysnmp                       7.1.29
pysnmp-lextudio              5.0.29
pysnmpcrypto                 0.0.4
pytest                       9.1.1
python-discovery             1.5.3
python-engineio              3.14.2
python-socketio              4.6.1
pytokens                     0.4.1
PyYAML                       6.0.3
referencing                  0.37.0
requests                     2.34.2
resolvelib                   1.0.1
rest.connector               23.10
rich                         15.0.0
rpds-py                      2026.6.3
ruamel.yaml                  0.19.1
ruamel.yaml.clib             0.2.15
scp                          0.16.1
setuptools                   65.5.1
six                          1.17.0
smmap                        5.0.3
snowballstemmer              3.1.1
stack-data                   0.6.3
subprocess-tee               0.4.2
textfsm                      2.1.0
tftpy                        0.8.0
tomli_w                      1.2.0
tomlkit                      0.15.1
tox                          4.60.1
tqdm                         4.70.0
traitlets                    5.16.1
transitions                  0.9.3
ttp                          0.10.1
ttp_templates                0.5.11
typing_extensions            4.16.0
typing-inspection            0.4.4
unicon                       23.10
unicon.plugins               23.10
urllib3                      2.7.0
virtualenv                   21.7.5
wcmatch                      11.0.1
wcwidth                      0.8.2
wheel                        0.48.0
xmltodict                    1.0.4
yamllint                     1.38.0
yamlloader                   1.6.0
yang.connector               23.10
yarl                         1.24.5
zipp                         4.1.0
(py3_venv) [niroshen@norn19a logging]$ pip list  | grep norn
nornir                       3.6.0
nornir-ansible               2023.12.28
nornir_jinja2                1.0.0
nornir_napalm                0.6.0
nornir-netbox                0.3.0
nornir-netmiko               1.0.1
nornir-utils                 0.3.0
(py3_venv) [niroshen@norn19a logging]$
(py3_venv) [niroshen@norn19a logging]$
(py3_venv) [niroshen@norn19a logging]$
(py3_venv) [niroshen@norn19a logging]$ python test_logging2.py
configure_vlan******************************************************************
* arista1 ** changed : True ****************************************************
vvvv configure_vlan ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
---- napalm_configure ** changed : True ---------------------------------------- INFO
@@ -21,6 +21,9 @@
 !
 vlan 2-7
 !
+vlan 124
+   name ntp_vlan2
+!
 management api http-commands
    protocol https ssl profile selfSignedSSLProfile
    no shutdown
^^^^ END configure_vlan ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* arista2 ** changed : True ****************************************************
vvvv configure_vlan ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
---- napalm_configure ** changed : True ---------------------------------------- INFO
@@ -21,6 +21,9 @@
 !
 vlan 2-7
 !
+vlan 124
+   name ntp_vlan2
+!
 management api http-commands
    protocol https ssl profile selfSignedSSLProfile
    no shutdown
^^^^ END configure_vlan ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* arista3 ** changed : True ****************************************************
vvvv configure_vlan ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
---- napalm_configure ** changed : True ---------------------------------------- INFO
@@ -21,6 +21,9 @@
 !
 vlan 2-7
 !
+vlan 124
+   name ntp_vlan2
+!
 management api http-commands
    protocol https ssl profile selfSignedSSLProfile
    no shutdown
^^^^ END configure_vlan ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* arista4 ** changed : True ****************************************************
vvvv configure_vlan ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
---- napalm_configure ** changed : True ---------------------------------------- INFO
@@ -21,6 +21,9 @@
 !
 vlan 2-7
 !
+vlan 124
+   name ntp_vlan2
+!
 management api http-commands
    protocol https ssl profile selfSignedSSLProfile
    no shutdown
^^^^ END configure_vlan ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* nxos1 ** changed : True ******************************************************
vvvv configure_vlan ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
---- napalm_configure ** changed : True ---------------------------------------- INFO
vlan 124
  name ntp_vlan2
^^^^ END configure_vlan ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* nxos2 ** changed : True ******************************************************
vvvv configure_vlan ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
---- napalm_configure ** changed : True ---------------------------------------- INFO
vlan 124
  name ntp_vlan2
^^^^ END configure_vlan ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(py3_venv) [niroshen@norn19a logging]$
(py3_venv) [niroshen@norn19a logging]$
(py3_venv) [niroshen@norn19a logging]$
(py3_venv) [niroshen@norn19a logging]$ cat test_logging2.py
from nornir import InitNornir
from nornir.core.filter import F
from nornir_utils.plugins.functions import print_result
from nornir_napalm.plugins.tasks import napalm_configure


def configure_vlan(task, vlan_id, vlan_name, dry_run=True):
    config_string = f"""vlan {vlan_id}
  name {vlan_name}"""
    task.run(task=napalm_configure, configuration=config_string, dry_run=dry_run)


def main():

    VLAN_ID = "124"
    VLAN_NAME = "ntp_vlan2"
    DRY_RUN = False

    nr = InitNornir(config_file="config.yaml")
    nr = nr.filter(F(groups__contains="eos") | F(groups__contains="nxos"))
    result = nr.run(
        task=configure_vlan, vlan_id=VLAN_ID, vlan_name=VLAN_NAME, dry_run=DRY_RUN
    )
    print_result(result)


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a logging]$ cat output.txt
2026-12-30 02:01:51,337 -       nornir -     INFO -   <module>() - Test message
2026-12-30 02:01:51,337 -       nornir -     INFO -   <module>() - Test message
2026-12-30 02:01:51,338 -       nornir -     INFO -   <module>() - Test message
2026-12-30 02:01:51,338 -       nornir -     INFO -   <module>() - Test message
2026-12-30 02:01:51,338 -       nornir - CRITICAL -   <module>() - Super critical
2026-12-30 02:01:51,338 -       nornir -    ERROR -   <module>() - Super error
2026-12-30 02:01:51,338 -       nornir -    DEBUG -   <module>() - Hello!!!
2026-12-30 02:01:51,338 -       nornir -  WARNING -   <module>() - Foo
2026-12-30 02:26:08,417 -  nornir.core -     INFO -        run() - Running task 'configure_vlan' with args {'vlan_id': '124', 'vlan_name': 'ntp_vlan2', 'dry_run': False} on 6 hosts
