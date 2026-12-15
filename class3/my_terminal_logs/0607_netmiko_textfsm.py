
(py3_venv) [niroshen@norn19a class3]$
(py3_venv) [niroshen@norn19a class3]$ ls
inventory_filtering   my_terminal_logs  netmiko_textfsm  resolution_and_preference_extras
inventory_preference  napalm_getters    nornir_pdb
(py3_venv) [niroshen@norn19a class3]$ cd netmiko_textfsm/
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ ls
config.yaml  test_tfsm.py
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ pip list | inc textf
-bash: inc: command not found
ERROR: Pipe to stdout was broken
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ pip list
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
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ q
-bash: q: command not found
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ pip list | grep textf
textfsm                      2.1.0
(py3_venv) [niroshen@norn19a netmiko_textfsm]$
(py3_venv) [niroshen@norn19a netmiko_textfsm]$
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ la
-bash: la: command not found
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ ls
config.yaml  test_tfsm.py
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ cat config.yaml
inventory:
  plugin: SimpleInventory
  options:
    host_file: "~/nornir_inventory/hosts.yaml"
    group_file: "~/nornir_inventory/groups.yaml"
    defaults_file: "~/nornir_inventory/defaults.yaml"

logging:
  log_file: nornir.out
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ cat ~/nornir_inventory/hosts.yaml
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
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ cat config.yaml
inventory:
  plugin: SimpleInventory
  options:
    host_file: "~/nornir_inventory/hosts.yaml"
    group_file: "~/nornir_inventory/groups.yaml"
    defaults_file: "~/nornir_inventory/defaults.yaml"

logging:
  log_file: nornir.out
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ cat ~/nornir_inventory/groups.yaml
---
ios:
  platform: ios
  connection_options:
    netmiko:
      platform: cisco_ios
      extras: {}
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
        global_delay_factor: 1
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
(py3_venv) [niroshen@norn19a netmiko_textfsm]$
(py3_venv) [niroshen@norn19a netmiko_textfsm]$
(py3_venv) [niroshen@norn19a netmiko_textfsm]$
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ cat config.yaml
inventory:
  plugin: SimpleInventory
  options:
    host_file: "~/nornir_inventory/hosts.yaml"
    group_file: "~/nornir_inventory/groups.yaml"
    defaults_file: "~/nornir_inventory/defaults.yaml"

logging:
  log_file: nornir.out
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ cat ~/nornir_inventory/defaults.yaml
---
username: pyclass
password: 88newclass
(py3_venv) [niroshen@norn19a netmiko_textfsm]$
(py3_venv) [niroshen@norn19a netmiko_textfsm]$
(py3_venv) [niroshen@norn19a netmiko_textfsm]$
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ cd ~
(py3_venv) [niroshen@norn19a ~]$ ls
VENV            ansible-hosts.ini  config.yaml   config_old.yaml  kirk-nor-notes  nornir.log        notes          python-libs
ansible-extras  collateral         config2.yaml  inventory        netmiko_tools   nornir_inventory  ntc-templates  tmp_ansible
(py3_venv) [niroshen@norn19a ~]$ cd ntc-templates/
(py3_venv) [niroshen@norn19a ntc-templates]$ ls
Dockerfile  README.md         changes_for_5.md  docs        ntc_templates  pyproject.toml  tests
LICENSE     changes_for_4.md  cli.py            mkdocs.yml  poetry.lock    tasks.py
(py3_venv) [niroshen@norn19a ntc-templates]$ cd ntc_templates/
(py3_venv) [niroshen@norn19a ntc_templates]$ ls
__init__.py  parse.py  templates
(py3_venv) [niroshen@norn19a ntc_templates]$ cd templates/
(py3_venv) [niroshen@norn19a templates]$ ls -l
total 4232
-rw-r--r--. 1 niroshen niroshen   529 Aug 25 14:44 aethra_atosnt_show_ip_routemap_work.textfsm
-rw-r--r--. 1 niroshen niroshen   987 Aug 25 14:44 alcatel_aos_show_chassis.textfsm
-rw-r--r--. 1 niroshen niroshen   472 Aug 25 14:44 alcatel_aos_show_interfaces_alias.textfsm
-rw-r--r--. 1 niroshen niroshen  3541 Aug 25 14:44 alcatel_aos_show_interfaces_ethernet.textfsm
-rw-r--r--. 1 niroshen niroshen  1043 Aug 25 14:44 alcatel_aos_show_interfaces_port.textfsm
-rw-r--r--. 1 niroshen niroshen  1403 Aug 25 14:44 alcatel_aos_show_interfaces_status.textfsm
-rw-r--r--. 1 niroshen niroshen   485 Aug 25 14:44 alcatel_aos_show_linkagg_alias.textfsm
-rw-r--r--. 1 niroshen niroshen   471 Aug 25 14:44 alcatel_aos_show_linkagg_port.textfsm
-rw-r--r--. 1 niroshen niroshen  2570 Aug 25 14:44 alcatel_aos_show_lldp_remote-system.textfsm
-rw-r--r--. 1 niroshen niroshen   765 Aug 25 14:44 alcatel_aos_show_mac-address-table.textfsm
-rw-r--r--. 1 niroshen niroshen   998 Aug 25 14:44 alcatel_aos_show_port-security.textfsm
-rw-r--r--. 1 niroshen niroshen   661 Aug 25 14:44 alcatel_aos_show_system.textfsm
-rw-r--r--. 1 niroshen niroshen   840 Aug 25 14:44 alcatel_aos_show_vlan.textfsm
-rw-r--r--. 1 niroshen niroshen   232 Aug 25 14:44 alcatel_aos_show_vlan_port.textfsm
-rw-r--r--. 1 niroshen niroshen   170 Aug 25 14:44 alcatel_sros_oam_mac-ping.textfsm
-rw-r--r--. 1 niroshen niroshen   867 Aug 25 14:44 alcatel_sros_ping.textfsm
-rw-r--r--. 1 niroshen niroshen   525 Aug 25 14:44 alcatel_sros_show_lag.textfsm
-rw-r--r--. 1 niroshen niroshen   884 Aug 25 14:44 alcatel_sros_show_lag_port.textfsm
-rw-r--r--. 1 niroshen niroshen   905 Aug 25 14:44 alcatel_sros_show_port.textfsm
-rw-r--r--. 1 niroshen niroshen   249 Aug 25 14:44 alcatel_sros_show_port_description.textfsm
-rw-r--r--. 1 niroshen niroshen   475 Aug 25 14:44 alcatel_sros_show_router_bgp_routes_vpn-ipv4.textfsm
-rw-r--r--. 1 niroshen niroshen   526 Aug 25 14:44 alcatel_sros_show_router_bgp_summary_family.textfsm
-rw-r--r--. 1 niroshen niroshen   668 Aug 25 14:44 alcatel_sros_show_router_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   318 Aug 25 14:44 alcatel_sros_show_router_isis_adjacency.textfsm
-rw-r--r--. 1 niroshen niroshen   336 Aug 25 14:44 alcatel_sros_show_router_isis_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   619 Aug 25 14:44 alcatel_sros_show_router_ldp_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   608 Aug 25 14:44 alcatel_sros_show_router_mpls_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   512 Aug 25 14:44 alcatel_sros_show_router_mpls_lsp.textfsm
-rw-r--r--. 1 niroshen niroshen   547 Aug 25 14:44 alcatel_sros_show_router_ospf_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   425 Aug 25 14:44 alcatel_sros_show_router_pim_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   649 Aug 25 14:44 alcatel_sros_show_router_rsvp_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   576 Aug 25 14:44 alcatel_sros_show_service_id_0_sap.textfsm
-rw-r--r--. 1 niroshen niroshen   544 Aug 25 14:44 alcatel_sros_show_service_id_base.textfsm
-rw-r--r--. 1 niroshen niroshen   697 Aug 25 14:44 alcatel_sros_show_service_id_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   668 Aug 25 14:44 alcatel_sros_show_service_sap-using.textfsm
-rw-r--r--. 1 niroshen niroshen   598 Aug 25 14:44 alcatel_sros_show_service_sdp-using.textfsm
-rw-r--r--. 1 niroshen niroshen   642 Aug 25 14:44 alcatel_sros_show_service_sdp.textfsm
-rw-r--r--. 1 niroshen niroshen   276 Aug 25 14:44 alcatel_sros_show_service_service-name-using.textfsm
-rw-r--r--. 1 niroshen niroshen   437 Aug 25 14:44 alcatel_sros_show_service_service-using.textfsm
-rw-r--r--. 1 niroshen niroshen   522 Aug 25 14:44 alcatel_sros_show_system_cpu.textfsm
-rw-r--r--. 1 niroshen niroshen   355 Aug 25 14:44 allied_telesis_awplus_show_arp.textfsm
-rw-r--r--. 1 niroshen niroshen   184 Aug 25 14:44 allied_telesis_awplus_show_etherchannel_summary.textfsm
-rw-r--r--. 1 niroshen niroshen  1647 Aug 25 14:44 allied_telesis_awplus_show_interface.textfsm
-rw-r--r--. 1 niroshen niroshen  1824 Aug 25 14:44 allied_telesis_awplus_show_interface_switchport.textfsm
-rw-r--r--. 1 niroshen niroshen   833 Aug 25 14:44 allied_telesis_awplus_show_ip_route.textfsm
-rw-r--r--. 1 niroshen niroshen  1582 Aug 25 14:44 allied_telesis_awplus_show_lldp_neighbors_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   222 Aug 25 14:44 allied_telesis_awplus_show_mac_address-table.textfsm
-rw-r--r--. 1 niroshen niroshen   706 Aug 25 14:44 allied_telesis_awplus_show_static-channel-group.textfsm
-rw-r--r--. 1 niroshen niroshen   831 Aug 25 14:44 allied_telesis_awplus_show_system.textfsm
-rw-r--r--. 1 niroshen niroshen  1243 Aug 25 14:44 allied_telesis_awplus_show_vlan_all.textfsm
-rw-r--r--. 1 niroshen niroshen   371 Aug 25 14:44 arista_eos_bash_df_-h.textfsm
-rw-r--r--. 1 niroshen niroshen  1016 Aug 25 14:44 arista_eos_dir.textfsm
-rw-r--r--. 1 niroshen niroshen   121 Aug 25 14:44 arista_eos_show_boot-config.textfsm
-rw-r--r--. 1 niroshen niroshen   226 Aug 25 14:44 arista_eos_show_clock.textfsm
-rw-r--r--. 1 niroshen niroshen   524 Aug 25 14:44 arista_eos_show_environment_cooling.textfsm
-rw-r--r--. 1 niroshen niroshen  1629 Aug 25 14:44 arista_eos_show_environment_power.textfsm
-rw-r--r--. 1 niroshen niroshen   525 Aug 25 14:44 arista_eos_show_environment_temperature.textfsm
-rw-r--r--. 1 niroshen niroshen   107 Aug 25 14:44 arista_eos_show_hostname.textfsm
-rw-r--r--. 1 niroshen niroshen  1734 Aug 25 14:44 arista_eos_show_interfaces.textfsm
-rw-r--r--. 1 niroshen niroshen   443 Aug 25 14:44 arista_eos_show_interfaces_description.textfsm
-rw-r--r--. 1 niroshen niroshen   474 Aug 25 14:44 arista_eos_show_interfaces_status.textfsm
-rw-r--r--. 1 niroshen niroshen   313 Aug 25 14:44 arista_eos_show_interfaces_transceiver.textfsm
-rw-r--r--. 1 niroshen niroshen   757 Aug 25 14:44 arista_eos_show_interfaces_transceiver_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   579 Aug 25 14:44 arista_eos_show_interfaces_transceiver_hardware.textfsm
-rw-r--r--. 1 niroshen niroshen  1815 Aug 25 14:44 arista_eos_show_inventory.textfsm
-rw-r--r--. 1 niroshen niroshen   517 Aug 25 14:44 arista_eos_show_ip_access-lists.textfsm
-rw-r--r--. 1 niroshen niroshen   246 Aug 25 14:44 arista_eos_show_ip_arp.textfsm
-rw-r--r--. 1 niroshen niroshen   664 Aug 25 14:44 arista_eos_show_ip_bgp.textfsm
-rw-r--r--. 1 niroshen niroshen  2254 Aug 25 14:44 arista_eos_show_ip_bgp_detail.textfsm
-rw-r--r--. 1 niroshen niroshen  1944 Aug 25 14:44 arista_eos_show_ip_bgp_summary.textfsm
-rw-r--r--. 1 niroshen niroshen   246 Aug 25 14:44 arista_eos_show_ip_helper-address.textfsm
-rw-r--r--. 1 niroshen niroshen   185 Aug 25 14:44 arista_eos_show_ip_interface_brief.textfsm
-rw-r--r--. 1 niroshen niroshen  1576 Aug 25 14:44 arista_eos_show_ip_mroute_vrf_all_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   736 Aug 25 14:44 arista_eos_show_ip_ospf_database.textfsm
-rw-r--r--. 1 niroshen niroshen   434 Aug 25 14:44 arista_eos_show_ip_ospf_interface_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   471 Aug 25 14:44 arista_eos_show_ip_ospf_neighbor.textfsm
-rw-r--r--. 1 niroshen niroshen   734 Aug 25 14:44 arista_eos_show_ip_ospf_summary.textfsm
-rw-r--r--. 1 niroshen niroshen  1062 Aug 25 14:44 arista_eos_show_ip_route.textfsm
-rw-r--r--. 1 niroshen niroshen  1101 Aug 25 14:44 arista_eos_show_ipv6_bgp_summary.textfsm
-rw-r--r--. 1 niroshen niroshen   358 Aug 25 14:44 arista_eos_show_isis_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen   270 Aug 25 14:44 arista_eos_show_lldp_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen   675 Aug 25 14:44 arista_eos_show_lldp_neighbors_detail.textfsm
-rw-r--r--. 1 niroshen niroshen  1677 Aug 25 14:44 arista_eos_show_mac_address-table.textfsm
-rw-r--r--. 1 niroshen niroshen   257 Aug 25 14:44 arista_eos_show_mac_security_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   303 Aug 25 14:44 arista_eos_show_mac_security_mka_counters.textfsm
-rw-r--r--. 1 niroshen niroshen  1431 Aug 25 14:44 arista_eos_show_mac_security_participants_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   279 Aug 25 14:44 arista_eos_show_mlag.textfsm
-rw-r--r--. 1 niroshen niroshen   716 Aug 25 14:44 arista_eos_show_module.textfsm
-rw-r--r--. 1 niroshen niroshen   564 Aug 25 14:44 arista_eos_show_pim_ipv4_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   430 Aug 25 14:44 arista_eos_show_pim_ipv4_neighbor.textfsm
-rw-r--r--. 1 niroshen niroshen  1227 Aug 25 14:44 arista_eos_show_port-channel_summary.textfsm
-rw-r--r--. 1 niroshen niroshen  5418 Aug 25 14:44 arista_eos_show_processes_top_once.textfsm
-rw-r--r--. 1 niroshen niroshen   573 Aug 25 14:44 arista_eos_show_reload_cause.textfsm
-rw-r--r--. 1 niroshen niroshen   275 Aug 25 14:44 arista_eos_show_snmp_community.textfsm
-rw-r--r--. 1 niroshen niroshen   710 Aug 25 14:44 arista_eos_show_version.textfsm
-rw-r--r--. 1 niroshen niroshen  6202 Aug 25 14:44 arista_eos_show_vlan.textfsm
-rw-r--r--. 1 niroshen niroshen  5969 Aug 25 14:44 arista_eos_show_vrf.textfsm
-rw-r--r--. 1 niroshen niroshen   701 Aug 25 14:44 aruba_aoscx_show_aaa_authentication_port-access_interface_all_client-status.textfsm
-rw-r--r--. 1 niroshen niroshen   344 Aug 25 14:44 aruba_aoscx_show_arp_all-vrfs.textfsm
-rw-r--r--. 1 niroshen niroshen   604 Aug 25 14:44 aruba_aoscx_show_bfd_all-vrfs.textfsm
-rw-r--r--. 1 niroshen niroshen   531 Aug 25 14:44 aruba_aoscx_show_bgp_all-vrfs_all_summary.textfsm
-rw-r--r--. 1 niroshen niroshen   531 Aug 25 14:44 aruba_aoscx_show_bgp_all_all-vrfs_summary.textfsm
-rw-r--r--. 1 niroshen niroshen  5224 Aug 25 14:44 aruba_aoscx_show_interface.textfsm
-rw-r--r--. 1 niroshen niroshen  4773 Aug 25 14:44 aruba_aoscx_show_interface_dom_detail.textfsm
-rw-r--r--. 1 niroshen niroshen  1377 Aug 25 14:44 aruba_aoscx_show_interface_mgmt.textfsm
-rw-r--r--. 1 niroshen niroshen   420 Aug 25 14:44 aruba_aoscx_show_ip_route_all-vrfs.textfsm
-rw-r--r--. 1 niroshen niroshen   986 Aug 25 14:44 aruba_aoscx_show_lldp_neighbors-info_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   262 Aug 25 14:44 aruba_aoscx_show_mac-address-table.textfsm
-rw-r--r--. 1 niroshen niroshen   409 Aug 25 14:44 aruba_aoscx_show_module.textfsm
-rw-r--r--. 1 niroshen niroshen   380 Aug 25 14:44 aruba_aoscx_show_ntp_associations.textfsm
-rw-r--r--. 1 niroshen niroshen   967 Aug 25 14:44 aruba_aoscx_show_system.textfsm
-rw-r--r--. 1 niroshen niroshen  1150 Aug 25 14:44 aruba_aoscx_show_vlan.textfsm
-rw-r--r--. 1 niroshen niroshen   466 Aug 25 14:44 aruba_aoscx_show_vrf.textfsm
-rw-r--r--. 1 niroshen niroshen   632 Aug 25 14:44 aruba_aoscx_show_vsf_detail.textfsm
-rw-r--r--. 1 niroshen niroshen  1478 Aug 25 14:44 aruba_os_show_ap_bss-table_details.textfsm
-rw-r--r--. 1 niroshen niroshen   768 Aug 25 14:44 aruba_os_show_ap_database.textfsm
-rw-r--r--. 1 niroshen niroshen  1044 Aug 25 14:44 aruba_os_show_ap_database_long.textfsm
-rw-r--r--. 1 niroshen niroshen   977 Aug 25 14:44 aruba_os_show_ap_radio-database.textfsm
-rw-r--r--. 1 niroshen niroshen   757 Aug 25 14:44 aruba_os_show_arp.textfsm
-rw-r--r--. 1 niroshen niroshen    83 Aug 25 14:44 aruba_os_show_hostname.textfsm
-rw-r--r--. 1 niroshen niroshen  1176 Aug 25 14:44 aruba_os_show_inventory.textfsm
-rw-r--r--. 1 niroshen niroshen   200 Aug 25 14:44 aruba_os_show_ip_interface_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   314 Aug 25 14:44 aruba_os_show_ipv6_interface_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   495 Aug 25 14:44 aruba_os_show_version.textfsm
-rw-r--r--. 1 niroshen niroshen   741 Aug 25 14:44 aruba_os_show_vlan.textfsm
-rw-r--r--. 1 niroshen niroshen   119 Aug 25 14:44 avaya_ers_show_interface_name.textfsm
-rw-r--r--. 1 niroshen niroshen   702 Aug 25 14:44 avaya_ers_show_logging_config.textfsm
-rw-r--r--. 1 niroshen niroshen   187 Aug 25 14:44 avaya_ers_show_mac-address-table.textfsm
-rw-r--r--. 1 niroshen niroshen   878 Aug 25 14:44 avaya_ers_show_mlt.textfsm
-rw-r--r--. 1 niroshen niroshen   607 Aug 25 14:44 avaya_ers_show_mlt_all-members.textfsm
-rw-r--r--. 1 niroshen niroshen  1825 Aug 25 14:44 avaya_ers_show_sys-info.textfsm
-rw-r--r--. 1 niroshen niroshen   495 Aug 25 14:44 avaya_ers_show_vlan.textfsm
-rw-r--r--. 1 niroshen niroshen   367 Aug 25 14:44 avaya_vsp_show_software.textfsm
-rw-r--r--. 1 niroshen niroshen   868 Aug 25 14:44 bogus_for_testing.textfsm
-rw-r--r--. 1 niroshen niroshen   651 Aug 25 14:44 broadcom_icos_show_isdp_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen   659 Aug 25 14:44 broadcom_icos_show_lldp_remote-device_all.textfsm
-rw-r--r--. 1 niroshen niroshen   480 Aug 25 14:44 broadcom_icos_show_mac-addr-table.textfsm
-rw-r--r--. 1 niroshen niroshen  1513 Aug 25 14:44 broadcom_icos_show_version.textfsm
-rw-r--r--. 1 niroshen niroshen   382 Aug 25 14:44 broadcom_icos_show_vlan_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   358 Aug 25 14:44 brocade_fastiron_show_arp.textfsm
-rw-r--r--. 1 niroshen niroshen  5683 Aug 25 14:44 brocade_fastiron_show_interfaces.textfsm
-rw-r--r--. 1 niroshen niroshen   704 Aug 25 14:44 brocade_fastiron_show_interfaces_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   367 Aug 25 14:44 brocade_fastiron_show_lag_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   424 Aug 25 14:44 brocade_fastiron_show_lldp_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen   988 Aug 25 14:44 brocade_fastiron_show_lldp_neighbors_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   384 Aug 25 14:44 brocade_fastiron_show_mac-address.textfsm
-rw-r--r--. 1 niroshen niroshen  1120 Aug 25 14:44 brocade_fastiron_show_metro.textfsm
-rw-r--r--. 1 niroshen niroshen   301 Aug 25 14:44 brocade_fastiron_show_monitor.textfsm
-rw-r--r--. 1 niroshen niroshen  2290 Aug 25 14:44 brocade_fastiron_show_running-config_vlan.textfsm
-rw-r--r--. 1 niroshen niroshen   847 Aug 25 14:44 brocade_fastiron_show_span.textfsm
-rw-r--r--. 1 niroshen niroshen   253 Aug 25 14:44 brocade_fastiron_show_topo.textfsm
-rw-r--r--. 1 niroshen niroshen  2990 Aug 25 14:44 brocade_fastiron_show_trunk.textfsm
-rw-r--r--. 1 niroshen niroshen  1629 Aug 25 14:44 brocade_fastiron_show_version.textfsm
-rw-r--r--. 1 niroshen niroshen  6614 Aug 25 14:44 brocade_netiron_show_interfaces.textfsm
-rw-r--r--. 1 niroshen niroshen   408 Aug 25 14:44 brocade_netiron_show_interfaces_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   367 Aug 25 14:44 brocade_netiron_show_lag_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   988 Aug 25 14:44 brocade_netiron_show_lldp_neighbors_detail.textfsm
-rw-r--r--. 1 niroshen niroshen  1071 Aug 25 14:44 brocade_netiron_show_metro.textfsm
-rw-r--r--. 1 niroshen niroshen   311 Aug 25 14:44 brocade_netiron_show_monitor_actual.textfsm
-rw-r--r--. 1 niroshen niroshen  1624 Aug 25 14:44 brocade_netiron_show_running-config_interface.textfsm
-rw-r--r--. 1 niroshen niroshen  2289 Aug 25 14:44 brocade_netiron_show_running-config_vlan.textfsm
-rw-r--r--. 1 niroshen niroshen   716 Aug 25 14:44 brocade_netiron_show_span.textfsm
-rw-r--r--. 1 niroshen niroshen   559 Aug 25 14:44 brocade_netiron_show_topo.textfsm
-rw-r--r--. 1 niroshen niroshen   167 Aug 25 14:44 checkpoint_gaia_fw_stat.textfsm
-rw-r--r--. 1 niroshen niroshen   192 Aug 25 14:44 checkpoint_gaia_show_arp_dynamic_all.textfsm
-rw-r--r--. 1 niroshen niroshen   398 Aug 25 14:44 checkpoint_gaia_show_asset_all.textfsm
-rw-r--r--. 1 niroshen niroshen   189 Aug 25 14:44 checkpoint_gaia_show_dns.textfsm
-rw-r--r--. 1 niroshen niroshen    71 Aug 25 14:44 checkpoint_gaia_show_domainname.textfsm
-rw-r--r--. 1 niroshen niroshen   849 Aug 25 14:44 checkpoint_gaia_show_interfaces_all.textfsm
-rw-r--r--. 1 niroshen niroshen   509 Aug 25 14:44 checkpoint_gaia_show_ipv6_route.textfsm
-rw-r--r--. 1 niroshen niroshen   159 Aug 25 14:44 checkpoint_gaia_show_lom.textfsm
-rw-r--r--. 1 niroshen niroshen   208 Aug 25 14:44 checkpoint_gaia_show_ntp_servers.textfsm
-rw-r--r--. 1 niroshen niroshen   550 Aug 25 14:44 checkpoint_gaia_show_route.textfsm
-rw-r--r--. 1 niroshen niroshen   236 Aug 25 14:44 checkpoint_gaia_show_version_all.textfsm
-rw-r--r--. 1 niroshen niroshen   115 Aug 25 14:44 checkpoint_gaia_show_virtual-system_all.textfsm
-rw-r--r--. 1 niroshen niroshen   419 Aug 25 14:44 ciena_saos_chassis_show_temperature.textfsm
-rw-r--r--. 1 niroshen niroshen  1656 Aug 25 14:44 ciena_saos_lldp_show_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen  1010 Aug 25 14:44 ciena_saos_port_show.textfsm
-rw-r--r--. 1 niroshen niroshen   897 Aug 25 14:44 ciena_saos_port_show_ethernet-config.textfsm
-rw-r--r--. 1 niroshen niroshen  1167 Aug 25 14:44 ciena_saos_port_show_network-config.textfsm
-rw-r--r--. 1 niroshen niroshen   690 Aug 25 14:44 ciena_saos_port_show_status.textfsm
-rw-r--r--. 1 niroshen niroshen   592 Aug 25 14:44 ciena_saos_port_xcvr_show.textfsm
-rw-r--r--. 1 niroshen niroshen   945 Aug 25 14:44 ciena_saos_rstp_show.textfsm
-rw-r--r--. 1 niroshen niroshen   623 Aug 25 14:44 ciena_saos_software_show.textfsm
-rw-r--r--. 1 niroshen niroshen   289 Aug 25 14:44 ciena_saos_ssh_server_show_key.textfsm
-rw-r--r--. 1 niroshen niroshen   556 Aug 25 14:44 ciena_saos_traffic-profiling_standard-profile_show.textfsm
-rw-r--r--. 1 niroshen niroshen   646 Aug 25 14:44 ciena_saos_vlan_show.textfsm
-rw-r--r--. 1 niroshen niroshen   714 Aug 25 14:44 cisco_apic_fabric_show_vlan_extended.textfsm
-rw-r--r--. 1 niroshen niroshen   695 Aug 25 14:44 cisco_asa_dir.textfsm
-rw-r--r--. 1 niroshen niroshen   737 Aug 25 14:44 cisco_asa_ping.textfsm
-rw-r--r--. 1 niroshen niroshen  6723 Aug 25 14:44 cisco_asa_show_access-list.textfsm
-rw-r--r--. 1 niroshen niroshen   423 Aug 25 14:44 cisco_asa_show_access-list_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   347 Aug 25 14:44 cisco_asa_show_arp.textfsm
-rw-r--r--. 1 niroshen niroshen  9761 Aug 25 14:44 cisco_asa_show_asp_drop.textfsm
-rw-r--r--. 1 niroshen niroshen   831 Aug 25 14:44 cisco_asa_show_asp_table_vpn-context_detail.textfsm
-rw-r--r--. 1 niroshen niroshen  1448 Aug 25 14:44 cisco_asa_show_bgp_summary.textfsm
-rw-r--r--. 1 niroshen niroshen   868 Aug 25 14:44 cisco_asa_show_cpu_usage_detailed.textfsm
-rw-r--r--. 1 niroshen niroshen   438 Aug 25 14:44 cisco_asa_show_crypto_ikev1_sa_detail.textfsm
-rw-r--r--. 1 niroshen niroshen  6136 Aug 25 14:44 cisco_asa_show_crypto_ipsec_sa.textfsm
-rw-r--r--. 1 niroshen niroshen  3036 Aug 25 14:44 cisco_asa_show_failover.textfsm
-rw-r--r--. 1 niroshen niroshen  4479 Aug 25 14:44 cisco_asa_show_interface.textfsm
-rw-r--r--. 1 niroshen niroshen  7392 Aug 25 14:44 cisco_asa_show_interface_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   289 Aug 25 14:44 cisco_asa_show_interface_ip_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   333 Aug 25 14:44 cisco_asa_show_inventory.textfsm
-rw-r--r--. 1 niroshen niroshen  6025 Aug 25 14:44 cisco_asa_show_license_all.textfsm
-rw-r--r--. 1 niroshen niroshen  2310 Aug 25 14:44 cisco_asa_show_logging.textfsm
-rw-r--r--. 1 niroshen niroshen   381 Aug 25 14:44 cisco_asa_show_module.textfsm
-rw-r--r--. 1 niroshen niroshen   540 Aug 25 14:44 cisco_asa_show_module_details.textfsm
-rw-r--r--. 1 niroshen niroshen   372 Aug 25 14:44 cisco_asa_show_module_status.textfsm
-rw-r--r--. 1 niroshen niroshen   105 Aug 25 14:44 cisco_asa_show_name.textfsm
-rw-r--r--. 1 niroshen niroshen  1626 Aug 25 14:44 cisco_asa_show_nat.textfsm
-rw-r--r--. 1 niroshen niroshen   581 Aug 25 14:44 cisco_asa_show_object-group_network.textfsm
-rw-r--r--. 1 niroshen niroshen   421 Aug 25 14:44 cisco_asa_show_ospf_interface_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   380 Aug 25 14:44 cisco_asa_show_ospf_neighbor.textfsm
-rw-r--r--. 1 niroshen niroshen  1346 Aug 25 14:44 cisco_asa_show_port-channel_summary.textfsm
-rw-r--r--. 1 niroshen niroshen   425 Aug 25 14:44 cisco_asa_show_resource_usage.textfsm
-rw-r--r--. 1 niroshen niroshen  2177 Aug 25 14:44 cisco_asa_show_route.textfsm
-rw-r--r--. 1 niroshen niroshen   175 Aug 25 14:44 cisco_asa_show_running-config_access-group.textfsm
-rw-r--r--. 1 niroshen niroshen  2278 Aug 25 14:44 cisco_asa_show_running-config_all_crypto_map.textfsm
-rw-r--r--. 1 niroshen niroshen   437 Aug 25 14:44 cisco_asa_show_running-config_crypto_ikev1.textfsm
-rw-r--r--. 1 niroshen niroshen  1212 Aug 25 14:44 cisco_asa_show_running-config_crypto_map.textfsm
-rw-r--r--. 1 niroshen niroshen  1726 Aug 25 14:44 cisco_asa_show_running-config_ipsec.textfsm
-rw-r--r--. 1 niroshen niroshen  1120 Aug 25 14:44 cisco_asa_show_running-config_object-group_service.textfsm
-rw-r--r--. 1 niroshen niroshen   573 Aug 25 14:44 cisco_asa_show_running-config_object_network.textfsm
-rw-r--r--. 1 niroshen niroshen   679 Aug 25 14:44 cisco_asa_show_running-config_object_service.textfsm
-rw-r--r--. 1 niroshen niroshen  4906 Aug 25 14:44 cisco_asa_show_running-config_tunnel-group.textfsm
-rw-r--r--. 1 niroshen niroshen  2555 Aug 25 14:44 cisco_asa_show_version.textfsm
-rw-r--r--. 1 niroshen niroshen  1625 Aug 25 14:44 cisco_asa_show_vpn-sessiondb.textfsm
-rw-r--r--. 1 niroshen niroshen  1828 Aug 25 14:44 cisco_asa_show_vpn-sessiondb_anyconnect.textfsm
-rw-r--r--. 1 niroshen niroshen  7475 Aug 25 14:44 cisco_asa_show_vpn-sessiondb_detail_l2l.textfsm
-rw-r--r--. 1 niroshen niroshen  1126 Aug 25 14:44 cisco_asa_show_xlate.textfsm
-rw-r--r--. 1 niroshen niroshen  1886 Aug 25 14:44 cisco_ftd_show_vpn-sessiondb_anyconnect.textfsm
-rw-r--r--. 1 niroshen niroshen   148 Aug 25 14:44 cisco_fxos_show_system_firmware.textfsm
-rw-r--r--. 1 niroshen niroshen   617 Aug 25 14:44 cisco_ios_dir.textfsm
-rw-r--r--. 1 niroshen niroshen   935 Aug 25 14:44 cisco_ios_ping.textfsm
-rw-r--r--. 1 niroshen niroshen  2038 Aug 25 14:44 cisco_ios_show_access-list.textfsm
-rw-r--r--. 1 niroshen niroshen   432 Aug 25 14:44 cisco_ios_show_access-session.textfsm
-rw-r--r--. 1 niroshen niroshen   953 Aug 25 14:44 cisco_ios_show_adjacency.textfsm
-rw-r--r--. 1 niroshen niroshen   358 Aug 25 14:44 cisco_ios_show_alert_counters.textfsm
-rw-r--r--. 1 niroshen niroshen   310 Aug 25 14:44 cisco_ios_show_aliases.textfsm
-rw-r--r--. 1 niroshen niroshen   402 Aug 25 14:44 cisco_ios_show_ap_cdp_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen  1013 Aug 25 14:44 cisco_ios_show_ap_summary.textfsm
-rw-r--r--. 1 niroshen niroshen   615 Aug 25 14:44 cisco_ios_show_archive.textfsm
-rw-r--r--. 1 niroshen niroshen   439 Aug 25 14:44 cisco_ios_show_arp.textfsm
-rw-r--r--. 1 niroshen niroshen   432 Aug 25 14:44 cisco_ios_show_authentication_sessions.textfsm
-rw-r--r--. 1 niroshen niroshen  2737 Aug 25 14:44 cisco_ios_show_authentication_sessions_method_details.textfsm
-rw-r--r--. 1 niroshen niroshen  2956 Aug 25 14:44 cisco_ios_show_bfd_neighbors_details.textfsm
-rw-r--r--. 1 niroshen niroshen  1645 Aug 25 14:44 cisco_ios_show_boot.textfsm
-rw-r--r--. 1 niroshen niroshen   264 Aug 25 14:44 cisco_ios_show_capability_feature_routing.textfsm
-rw-r--r--. 1 niroshen niroshen   559 Aug 25 14:44 cisco_ios_show_cdp_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen   961 Aug 25 14:44 cisco_ios_show_cdp_neighbors_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   323 Aug 25 14:44 cisco_ios_show_clock.textfsm
-rw-r--r--. 1 niroshen niroshen  2327 Aug 25 14:44 cisco_ios_show_controller_t1.textfsm
-rw-r--r--. 1 niroshen niroshen  6124 Aug 25 14:44 cisco_ios_show_crypto_ipsec_sa_detail.textfsm
-rw-r--r--. 1 niroshen niroshen  2174 Aug 25 14:44 cisco_ios_show_crypto_pki_certificates.textfsm
-rw-r--r--. 1 niroshen niroshen  1432 Aug 25 14:44 cisco_ios_show_crypto_session_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   295 Aug 25 14:44 cisco_ios_show_cts_credentials.textfsm
-rw-r--r--. 1 niroshen niroshen  1191 Aug 25 14:44 cisco_ios_show_cts_pacs.textfsm
-rw-r--r--. 1 niroshen niroshen  1047 Aug 25 14:44 cisco_ios_show_dhcp_lease.textfsm
-rw-r--r--. 1 niroshen niroshen   491 Aug 25 14:44 cisco_ios_show_dmvpn.textfsm
-rw-r--r--. 1 niroshen niroshen  1367 Aug 25 14:44 cisco_ios_show_dot1x_all.textfsm
-rw-r--r--. 1 niroshen niroshen   277 Aug 25 14:44 cisco_ios_show_endpoint-tracker.textfsm
-rw-r--r--. 1 niroshen niroshen   320 Aug 25 14:44 cisco_ios_show_endpoint-tracker_tracker-group.textfsm
-rw-r--r--. 1 niroshen niroshen   809 Aug 25 14:44 cisco_ios_show_environment_power_all.textfsm
-rw-r--r--. 1 niroshen niroshen  1603 Aug 25 14:44 cisco_ios_show_environment_temperature.textfsm
-rw-r--r--. 1 niroshen niroshen  1326 Aug 25 14:44 cisco_ios_show_etherchannel_summary.textfsm
-rw-r--r--. 1 niroshen niroshen   224 Aug 25 14:44 cisco_ios_show_file_systems.textfsm
-rw-r--r--. 1 niroshen niroshen   454 Aug 25 14:44 cisco_ios_show_hosts_summary.textfsm
-rw-r--r--. 1 niroshen niroshen  1244 Aug 25 14:44 cisco_ios_show_interface_link.textfsm
-rw-r--r--. 1 niroshen niroshen   634 Aug 25 14:44 cisco_ios_show_interface_transceiver.textfsm
-rw-r--r--. 1 niroshen niroshen  3085 Aug 25 14:44 cisco_ios_show_interfaces.textfsm
-rw-r--r--. 1 niroshen niroshen   423 Aug 25 14:44 cisco_ios_show_interfaces_description.textfsm
-rw-r--r--. 1 niroshen niroshen   873 Aug 25 14:44 cisco_ios_show_interfaces_status.textfsm
-rw-r--r--. 1 niroshen niroshen   231 Aug 25 14:44 cisco_ios_show_interfaces_status_err-disabled.textfsm
-rw-r--r--. 1 niroshen niroshen  4898 Aug 25 14:44 cisco_ios_show_interfaces_switchport.textfsm
-rw-r--r--. 1 niroshen niroshen   570 Aug 25 14:44 cisco_ios_show_inventory.textfsm
-rw-r--r--. 1 niroshen niroshen  2587 Aug 25 14:44 cisco_ios_show_ip_access-lists.textfsm
-rw-r--r--. 1 niroshen niroshen   558 Aug 25 14:44 cisco_ios_show_ip_arp.textfsm
-rw-r--r--. 1 niroshen niroshen  2029 Aug 25 14:44 cisco_ios_show_ip_bgp.textfsm
-rw-r--r--. 1 niroshen niroshen  1706 Aug 25 14:44 cisco_ios_show_ip_bgp_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen  2011 Aug 25 14:44 cisco_ios_show_ip_bgp_neighbors_advertised-routes.textfsm
-rw-r--r--. 1 niroshen niroshen   892 Aug 25 14:44 cisco_ios_show_ip_bgp_summary.textfsm
-rw-r--r--. 1 niroshen niroshen  1923 Aug 25 14:44 cisco_ios_show_ip_bgp_vpnv4_all_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen  1286 Aug 25 14:44 cisco_ios_show_ip_cef.textfsm
-rw-r--r--. 1 niroshen niroshen  3323 Aug 25 14:44 cisco_ios_show_ip_cef_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   740 Aug 25 14:44 cisco_ios_show_ip_device_tracking_all.textfsm
-rw-r--r--. 1 niroshen niroshen   469 Aug 25 14:44 cisco_ios_show_ip_dhcp_binding.textfsm
-rw-r--r--. 1 niroshen niroshen   557 Aug 25 14:44 cisco_ios_show_ip_dhcp_snooping_binding.textfsm
-rw-r--r--. 1 niroshen niroshen  2669 Aug 25 14:44 cisco_ios_show_ip_eigrp_interfaces_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   779 Aug 25 14:44 cisco_ios_show_ip_eigrp_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen  1175 Aug 25 14:44 cisco_ios_show_ip_eigrp_neighbors_detail.textfsm
-rw-r--r--. 1 niroshen niroshen  2652 Aug 25 14:44 cisco_ios_show_ip_eigrp_topology.textfsm
-rwxr-xr-x. 1 niroshen niroshen   459 Aug 25 14:44 cisco_ios_show_ip_flow_toptalkers.textfsm
-rw-r--r--. 1 niroshen niroshen  4260 Aug 25 14:44 cisco_ios_show_ip_http_server_status.textfsm
-rw-r--r--. 1 niroshen niroshen  1975 Aug 25 14:44 cisco_ios_show_ip_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   314 Aug 25 14:44 cisco_ios_show_ip_interface_brief.textfsm
-rw-r--r--. 1 niroshen niroshen  1378 Aug 25 14:44 cisco_ios_show_ip_mroute.textfsm
-rw-r--r--. 1 niroshen niroshen   645 Aug 25 14:44 cisco_ios_show_ip_nat_translations.textfsm
-rw-r--r--. 1 niroshen niroshen   776 Aug 25 14:44 cisco_ios_show_ip_ospf_database.textfsm
-rw-r--r--. 1 niroshen niroshen  1362 Aug 25 14:44 cisco_ios_show_ip_ospf_database_network.textfsm
-rw-r--r--. 1 niroshen niroshen  1807 Aug 25 14:44 cisco_ios_show_ip_ospf_database_router.textfsm
-rw-r--r--. 1 niroshen niroshen   444 Aug 25 14:44 cisco_ios_show_ip_ospf_interface_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   389 Aug 25 14:44 cisco_ios_show_ip_ospf_neighbor.textfsm
-rw-r--r--. 1 niroshen niroshen  1702 Aug 25 14:44 cisco_ios_show_ip_ospf_neighbor_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   436 Aug 25 14:44 cisco_ios_show_ip_prefix-list.textfsm
-rw-r--r--. 1 niroshen niroshen  2612 Aug 25 14:44 cisco_ios_show_ip_route.textfsm
-rw-r--r--. 1 niroshen niroshen  1389 Aug 25 14:44 cisco_ios_show_ip_route_summary.textfsm
-rw-r--r--. 1 niroshen niroshen   593 Aug 25 14:44 cisco_ios_show_ip_source_binding.textfsm
-rw-r--r--. 1 niroshen niroshen   474 Aug 25 14:44 cisco_ios_show_ip_vrf_interfaces.textfsm
-rw-r--r--. 1 niroshen niroshen   917 Aug 25 14:44 cisco_ios_show_ipv6_access-lists.textfsm
-rw-r--r--. 1 niroshen niroshen   426 Aug 25 14:44 cisco_ios_show_ipv6_interface_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   387 Aug 25 14:44 cisco_ios_show_ipv6_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen   523 Aug 25 14:44 cisco_ios_show_ipv6_route.textfsm
-rw-r--r--. 1 niroshen niroshen   956 Aug 25 14:44 cisco_ios_show_isdn_status.textfsm
-rw-r--r--. 1 niroshen niroshen   412 Aug 25 14:44 cisco_ios_show_isis_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen   547 Aug 25 14:44 cisco_ios_show_license.textfsm
-rw-r--r--. 1 niroshen niroshen  2065 Aug 25 14:44 cisco_ios_show_license_status.textfsm
-rw-r--r--. 1 niroshen niroshen   643 Aug 25 14:44 cisco_ios_show_lldp_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen  2821 Aug 25 14:44 cisco_ios_show_lldp_neighbors_detail.textfsm
-rw-r--r--. 1 niroshen niroshen  5837 Aug 25 14:44 cisco_ios_show_logging.textfsm
-rw-r--r--. 1 niroshen niroshen  4305 Aug 25 14:44 cisco_ios_show_mac-address-table.textfsm
-rw-r--r--. 1 niroshen niroshen  1088 Aug 25 14:44 cisco_ios_show_module.textfsm
-rw-r--r--. 1 niroshen niroshen   585 Aug 25 14:44 cisco_ios_show_module_online_diag.textfsm
-rw-r--r--. 1 niroshen niroshen  1138 Aug 25 14:44 cisco_ios_show_module_status.textfsm
-rw-r--r--. 1 niroshen niroshen   760 Aug 25 14:44 cisco_ios_show_module_submodule.textfsm
-rw-r--r--. 1 niroshen niroshen   350 Aug 25 14:44 cisco_ios_show_mpls_interfaces.textfsm
-rw-r--r--. 1 niroshen niroshen   406 Aug 25 14:44 cisco_ios_show_mpls_l2transport_vc.textfsm
-rw-r--r--. 1 niroshen niroshen   391 Aug 25 14:44 cisco_ios_show_nve_peers.textfsm
-rw-r--r--. 1 niroshen niroshen   346 Aug 25 14:44 cisco_ios_show_nve_vni.textfsm
-rw-r--r--. 1 niroshen niroshen  1653 Aug 25 14:44 cisco_ios_show_object-group.textfsm
-rw-r--r--. 1 niroshen niroshen   405 Aug 25 14:44 cisco_ios_show_platform.textfsm
-rw-r--r--. 1 niroshen niroshen  1072 Aug 25 14:44 cisco_ios_show_platform_diag.textfsm
-rw-r--r--. 1 niroshen niroshen  1293 Aug 25 14:44 cisco_ios_show_policy-map.textfsm
-rw-r--r--. 1 niroshen niroshen   974 Aug 25 14:44 cisco_ios_show_port-security_interface_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   922 Aug 25 14:44 cisco_ios_show_power_available.textfsm
-rw-r--r--. 1 niroshen niroshen  1166 Aug 25 14:44 cisco_ios_show_power_inline.textfsm
-rw-r--r--. 1 niroshen niroshen   684 Aug 25 14:44 cisco_ios_show_power_status.textfsm
-rw-r--r--. 1 niroshen niroshen   314 Aug 25 14:44 cisco_ios_show_power_supplies.textfsm
-rw-r--r--. 1 niroshen niroshen   193 Aug 25 14:44 cisco_ios_show_power_used.textfsm
-rw-r--r--. 1 niroshen niroshen   998 Aug 25 14:44 cisco_ios_show_processes_cpu.textfsm
-rw-r--r--. 1 niroshen niroshen   640 Aug 25 14:44 cisco_ios_show_processes_memory_sorted.textfsm
-rw-r--r--. 1 niroshen niroshen  4113 Aug 25 14:44 cisco_ios_show_redundancy.textfsm
-rw-r--r--. 1 niroshen niroshen   312 Aug 25 14:44 cisco_ios_show_rep_topology.textfsm
-rw-r--r--. 1 niroshen niroshen   784 Aug 25 14:44 cisco_ios_show_route-map.textfsm
-rw-r--r--. 1 niroshen niroshen  1307 Aug 25 14:44 cisco_ios_show_running-config_interface.textfsm
-rw-r--r--. 1 niroshen niroshen  3318 Aug 25 14:44 cisco_ios_show_running-config_partition_access-list.textfsm
-rw-r--r--. 1 niroshen niroshen  1034 Aug 25 14:44 cisco_ios_show_running-config_partition_route-map.textfsm
-rw-r--r--. 1 niroshen niroshen   817 Aug 25 14:44 cisco_ios_show_sdwan_bfd_sessions_table.textfsm
-rw-r--r--. 1 niroshen niroshen   273 Aug 25 14:44 cisco_ios_show_sdwan_bfd_summary.textfsm
-rw-r--r--. 1 niroshen niroshen   864 Aug 25 14:44 cisco_ios_show_sdwan_control_connections.textfsm
-rw-r--r--. 1 niroshen niroshen   685 Aug 25 14:44 cisco_ios_show_sdwan_omp_peers.textfsm
-rw-r--r--. 1 niroshen niroshen  1414 Aug 25 14:44 cisco_ios_show_sdwan_tunnel_statistics_table.textfsm
-rw-r--r--. 1 niroshen niroshen   496 Aug 25 14:44 cisco_ios_show_snmp_community.textfsm
-rw-r--r--. 1 niroshen niroshen   802 Aug 25 14:44 cisco_ios_show_snmp_group.textfsm
-rw-r--r--. 1 niroshen niroshen   668 Aug 25 14:44 cisco_ios_show_snmp_user.textfsm
-rw-r--r--. 1 niroshen niroshen   413 Aug 25 14:44 cisco_ios_show_spanning-tree.textfsm
-rw-r--r--. 1 niroshen niroshen   551 Aug 25 14:44 cisco_ios_show_spanning-tree_root.textfsm
-rw-r--r--. 1 niroshen niroshen   569 Aug 25 14:44 cisco_ios_show_stack-power.textfsm
-rw-r--r--. 1 niroshen niroshen  2018 Aug 25 14:44 cisco_ios_show_standby.textfsm
-rw-r--r--. 1 niroshen niroshen   660 Aug 25 14:44 cisco_ios_show_standby_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   581 Aug 25 14:44 cisco_ios_show_switch_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   357 Aug 25 14:44 cisco_ios_show_switch_detail_stack_ports.textfsm
-rw-r--r--. 1 niroshen niroshen   685 Aug 25 14:44 cisco_ios_show_switch_virtual.textfsm
-rw-r--r--. 1 niroshen niroshen  1096 Aug 25 14:44 cisco_ios_show_tacacs.textfsm
-rw-r--r--. 1 niroshen niroshen   404 Aug 25 14:44 cisco_ios_show_users.textfsm
-rw-r--r--. 1 niroshen niroshen  1860 Aug 25 14:44 cisco_ios_show_version.textfsm
-rw-r--r--. 1 niroshen niroshen  6342 Aug 25 14:44 cisco_ios_show_vlan.textfsm
-rw-r--r--. 1 niroshen niroshen   146 Aug 25 14:44 cisco_ios_show_vlan_group.textfsm
-rw-r--r--. 1 niroshen niroshen  1626 Aug 25 14:44 cisco_ios_show_vlans.textfsm
-rw-r--r--. 1 niroshen niroshen   684 Aug 25 14:44 cisco_ios_show_vrf.textfsm
-rw-r--r--. 1 niroshen niroshen  1108 Aug 25 14:44 cisco_ios_show_vrf_detail.textfsm
-rw-r--r--. 1 niroshen niroshen  1654 Aug 25 14:44 cisco_ios_show_vrrp_all.textfsm
-rw-r--r--. 1 niroshen niroshen  1802 Aug 25 14:44 cisco_ios_show_vrrp_brief.textfsm
-rw-r--r--. 1 niroshen niroshen  1109 Aug 25 14:44 cisco_ios_show_vtp_status.textfsm
-rw-r--r--. 1 niroshen niroshen   503 Aug 25 14:44 cisco_ios_show_wireless_tag_policy_summary.textfsm
-rw-r--r--. 1 niroshen niroshen  1654 Aug 25 14:44 cisco_ios_traceroute.textfsm
-rw-r--r--. 1 niroshen niroshen   971 Aug 25 14:44 cisco_nvfis_show_bridge-settings.textfsm
-rw-r--r--. 1 niroshen niroshen   214 Aug 25 14:44 cisco_nvfis_show_configuration_commit_changes.textfsm
-rw-r--r--. 1 niroshen niroshen   245 Aug 25 14:44 cisco_nvfis_show_nic.textfsm
-rw-r--r--. 1 niroshen niroshen   159 Aug 25 14:44 cisco_nvfis_show_running-config_snmp_enable.textfsm
-rw-r--r--. 1 niroshen niroshen   292 Aug 25 14:44 cisco_nvfis_show_running-config_snmp_group.textfsm
-rw-r--r--. 1 niroshen niroshen   385 Aug 25 14:44 cisco_nvfis_show_running-config_snmp_host.textfsm
-rw-r--r--. 1 niroshen niroshen   437 Aug 25 14:44 cisco_nvfis_show_running-config_snmp_user.textfsm
-rw-r--r--. 1 niroshen niroshen   394 Aug 25 14:44 cisco_nvfis_show_running-config_system_settings.textfsm
-rw-r--r--. 1 niroshen niroshen   516 Aug 25 14:44 cisco_nvfis_show_running-config_system_time.textfsm
-rw-r--r--. 1 niroshen niroshen   309 Aug 25 14:44 cisco_nvfis_show_running-config_system_upgrade.textfsm
-rw-r--r--. 1 niroshen niroshen   177 Aug 25 14:44 cisco_nvfis_show_version.textfsm
-rw-r--r--. 1 niroshen niroshen   460 Aug 25 14:44 cisco_nxos_dir.textfsm
-rw-r--r--. 1 niroshen niroshen  1781 Aug 25 14:44 cisco_nxos_show_access-lists.textfsm
-rw-r--r--. 1 niroshen niroshen   505 Aug 25 14:44 cisco_nxos_show_bfd_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen  1497 Aug 25 14:44 cisco_nxos_show_bgp_vrf_all_ipv4_unicast_detail.textfsm
-rw-r--r--. 1 niroshen niroshen  1856 Aug 25 14:44 cisco_nxos_show_bgp_vrf_all_ipv4_unicast_neighbors_routes.textfsm
-rw-r--r--. 1 niroshen niroshen   482 Aug 25 14:44 cisco_nxos_show_cdp_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen   763 Aug 25 14:44 cisco_nxos_show_cdp_neighbors_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   203 Aug 25 14:44 cisco_nxos_show_clock.textfsm
-rw-r--r--. 1 niroshen niroshen   210 Aug 25 14:44 cisco_nxos_show_configuration_session_summary.textfsm
-rw-r--r--. 1 niroshen niroshen   954 Aug 25 14:44 cisco_nxos_show_cts_interface_all.textfsm
-rw-r--r--. 1 niroshen niroshen   233 Aug 25 14:44 cisco_nxos_show_cts_interface_brief.textfsm
-rw-r--r--. 1 niroshen niroshen  2143 Aug 25 14:44 cisco_nxos_show_environment.textfsm
-rw-r--r--. 1 niroshen niroshen   384 Aug 25 14:44 cisco_nxos_show_environment_temperature.textfsm
-rw-r--r--. 1 niroshen niroshen   412 Aug 25 14:44 cisco_nxos_show_fabricpath_route.textfsm
-rw-r--r--. 1 niroshen niroshen   147 Aug 25 14:44 cisco_nxos_show_feature.textfsm
-rw-r--r--. 1 niroshen niroshen   178 Aug 25 14:44 cisco_nxos_show_fex.textfsm
-rw-r--r--. 1 niroshen niroshen  1002 Aug 25 14:44 cisco_nxos_show_fex_id.textfsm
-rw-r--r--. 1 niroshen niroshen   491 Aug 25 14:44 cisco_nxos_show_flogi_database.textfsm
-rw-r--r--. 1 niroshen niroshen  1083 Aug 25 14:44 cisco_nxos_show_forwarding_adjacency.textfsm
-rw-r--r--. 1 niroshen niroshen  1041 Aug 25 14:44 cisco_nxos_show_forwarding_ipv4_route.textfsm
-rw-r--r--. 1 niroshen niroshen 18876 Aug 25 14:44 cisco_nxos_show_hardware_internal_bigsur_all-ports_detail.textfsm
-rw-r--r--. 1 niroshen niroshen    57 Aug 25 14:44 cisco_nxos_show_hostname.textfsm
-rw-r--r--. 1 niroshen niroshen  2413 Aug 25 14:44 cisco_nxos_show_hsrp_all.textfsm
-rw-r--r--. 1 niroshen niroshen  6475 Aug 25 14:44 cisco_nxos_show_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   225 Aug 25 14:44 cisco_nxos_show_interface_breakout.textfsm
-rw-r--r--. 1 niroshen niroshen  2212 Aug 25 14:44 cisco_nxos_show_interface_brief.textfsm
-rw-r--r--. 1 niroshen niroshen  2309 Aug 25 14:44 cisco_nxos_show_interface_capabilities.textfsm
-rw-r--r--. 1 niroshen niroshen   394 Aug 25 14:44 cisco_nxos_show_interface_description.textfsm
-rw-r--r--. 1 niroshen niroshen   203 Aug 25 14:44 cisco_nxos_show_interface_snmp-ifindex.textfsm
-rw-r--r--. 1 niroshen niroshen   650 Aug 25 14:44 cisco_nxos_show_interface_status.textfsm
-rw-r--r--. 1 niroshen niroshen   259 Aug 25 14:44 cisco_nxos_show_interface_status_err-disabled.textfsm
-rw-r--r--. 1 niroshen niroshen   812 Aug 25 14:44 cisco_nxos_show_interface_switchport.textfsm
-rw-r--r--. 1 niroshen niroshen  1437 Aug 25 14:44 cisco_nxos_show_interface_transceiver.textfsm
-rw-r--r--. 1 niroshen niroshen  2240 Aug 25 14:44 cisco_nxos_show_interface_transceiver_details.textfsm
-rw-r--r--. 1 niroshen niroshen   500 Aug 25 14:44 cisco_nxos_show_inventory.textfsm
-rw-r--r--. 1 niroshen niroshen   716 Aug 25 14:44 cisco_nxos_show_ip_adjacency.textfsm
-rw-r--r--. 1 niroshen niroshen   322 Aug 25 14:44 cisco_nxos_show_ip_arp.textfsm
-rw-r--r--. 1 niroshen niroshen   461 Aug 25 14:44 cisco_nxos_show_ip_arp_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   584 Aug 25 14:44 cisco_nxos_show_ip_arp_detail_vrf_all.textfsm
-rw-r--r--. 1 niroshen niroshen  2778 Aug 25 14:44 cisco_nxos_show_ip_bgp.textfsm
-rw-r--r--. 1 niroshen niroshen  4849 Aug 25 14:44 cisco_nxos_show_ip_bgp_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen  1108 Aug 25 14:44 cisco_nxos_show_ip_bgp_summary.textfsm
-rw-r--r--. 1 niroshen niroshen  1014 Aug 25 14:44 cisco_nxos_show_ip_bgp_summary_vrf.textfsm
-rw-r--r--. 1 niroshen niroshen   714 Aug 25 14:44 cisco_nxos_show_ip_community-list.textfsm
-rw-r--r--. 1 niroshen niroshen   283 Aug 25 14:44 cisco_nxos_show_ip_dhcp_relay_address.textfsm
-rw-r--r--. 1 niroshen niroshen  3956 Aug 25 14:44 cisco_nxos_show_ip_dhcp_snooping_statistics.textfsm
-rw-r--r--. 1 niroshen niroshen   634 Aug 25 14:44 cisco_nxos_show_ip_eigrp_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen  5936 Aug 25 14:44 cisco_nxos_show_ip_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   431 Aug 25 14:44 cisco_nxos_show_ip_interface_brief.textfsm
-rw-r--r--. 1 niroshen niroshen  5294 Aug 25 14:44 cisco_nxos_show_ip_interface_vrf_all.textfsm
-rw-r--r--. 1 niroshen niroshen   934 Aug 25 14:44 cisco_nxos_show_ip_mroutes_vrf_all.textfsm
-rw-r--r--. 1 niroshen niroshen   665 Aug 25 14:44 cisco_nxos_show_ip_msdp_summary_vrf_all.textfsm
-rw-r--r--. 1 niroshen niroshen   680 Aug 25 14:44 cisco_nxos_show_ip_ospf_database.textfsm
-rw-r--r--. 1 niroshen niroshen   526 Aug 25 14:44 cisco_nxos_show_ip_ospf_interface_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   375 Aug 25 14:44 cisco_nxos_show_ip_ospf_neighbor.textfsm
-rw-r--r--. 1 niroshen niroshen   453 Aug 25 14:44 cisco_nxos_show_ip_pim_group-range_vrf_all.textfsm
-rw-r--r--. 1 niroshen niroshen   480 Aug 25 14:44 cisco_nxos_show_ip_pim_interface_brief_vrf_all.textfsm
-rw-r--r--. 1 niroshen niroshen   636 Aug 25 14:44 cisco_nxos_show_ip_pim_neighbor_vrf_all.textfsm
-rw-r--r--. 1 niroshen niroshen   546 Aug 25 14:44 cisco_nxos_show_ip_pim_rp_vrf_all.textfsm
-rw-r--r--. 1 niroshen niroshen  2090 Aug 25 14:44 cisco_nxos_show_ip_route.textfsm
-rw-r--r--. 1 niroshen niroshen   244 Aug 25 14:44 cisco_nxos_show_ipv6_interface_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   260 Aug 25 14:44 cisco_nxos_show_l2rib_internal_permanently-frozen-list.textfsm
-rw-r--r--. 1 niroshen niroshen   811 Aug 25 14:44 cisco_nxos_show_license_usage.textfsm
-rw-r--r--. 1 niroshen niroshen   361 Aug 25 14:44 cisco_nxos_show_lldp_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen   747 Aug 25 14:44 cisco_nxos_show_lldp_neighbors_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   310 Aug 25 14:44 cisco_nxos_show_mac_address-table.textfsm
-rw-r--r--. 1 niroshen niroshen   382 Aug 25 14:44 cisco_nxos_show_module.textfsm
-rw-r--r--. 1 niroshen niroshen   302 Aug 25 14:44 cisco_nxos_show_nve_peers.textfsm
-rw-r--r--. 1 niroshen niroshen   548 Aug 25 14:44 cisco_nxos_show_nve_vni.textfsm
-rw-r--r--. 1 niroshen niroshen   739 Aug 25 14:44 cisco_nxos_show_nve_vni_interface_nve_1_detail.textfsm
-rw-r--r--. 1 niroshen niroshen  2786 Aug 25 14:44 cisco_nxos_show_port-channel_summary.textfsm
-rw-r--r--. 1 niroshen niroshen   234 Aug 25 14:44 cisco_nxos_show_processes_cpu.textfsm
-rw-r--r--. 1 niroshen niroshen   698 Aug 25 14:44 cisco_nxos_show_route-map.textfsm
-rw-r--r--. 1 niroshen niroshen   495 Aug 25 14:44 cisco_nxos_show_spanning-tree_root.textfsm
-rw-r--r--. 1 niroshen niroshen   339 Aug 25 14:44 cisco_nxos_show_switching-mode.textfsm
-rw-r--r--. 1 niroshen niroshen   312 Aug 25 14:44 cisco_nxos_show_vdc.textfsm
-rwxr-xr-x. 1 niroshen niroshen   765 Aug 25 14:44 cisco_nxos_show_version.textfsm
-rw-r--r--. 1 niroshen niroshen  6325 Aug 25 14:44 cisco_nxos_show_vlan.textfsm
-rw-r--r--. 1 niroshen niroshen    99 Aug 25 14:44 cisco_nxos_show_vpc.textfsm
-rw-r--r--. 1 niroshen niroshen   279 Aug 25 14:44 cisco_nxos_show_vrf.textfsm
-rw-r--r--. 1 niroshen niroshen   751 Aug 25 14:44 cisco_nxos_show_vrf_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   239 Aug 25 14:44 cisco_nxos_show_vrf_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   403 Aug 25 14:44 cisco_s300_show_interfaces_description.textfsm
-rw-r--r--. 1 niroshen niroshen   594 Aug 25 14:44 cisco_s300_show_interfaces_status.textfsm
-rw-r--r--. 1 niroshen niroshen  1468 Aug 25 14:44 cisco_s300_show_interfaces_switchport.textfsm
-rw-r--r--. 1 niroshen niroshen   907 Aug 25 14:44 cisco_s300_show_ip_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   584 Aug 25 14:44 cisco_s300_show_lldp_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen   336 Aug 25 14:44 cisco_s300_show_mac_address-table.textfsm
-rw-r--r--. 1 niroshen niroshen   601 Aug 25 14:44 cisco_s300_show_system.textfsm
-rw-r--r--. 1 niroshen niroshen   116 Aug 25 14:44 cisco_s300_show_system_id.textfsm
-rw-r--r--. 1 niroshen niroshen   442 Aug 25 14:44 cisco_s300_show_version.textfsm
-rw-r--r--. 1 niroshen niroshen   828 Aug 25 14:44 cisco_s300_show_vlan.textfsm
-rw-r--r--. 1 niroshen niroshen   349 Aug 25 14:44 cisco_viptela_show_arp.textfsm
-rw-r--r--. 1 niroshen niroshen   801 Aug 25 14:44 cisco_viptela_show_control_connections.textfsm
-rw-r--r--. 1 niroshen niroshen   914 Aug 25 14:44 cisco_viptela_show_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   587 Aug 25 14:44 cisco_viptela_show_omp_peers.textfsm
-rw-r--r--. 1 niroshen niroshen  3156 Aug 25 14:44 cisco_wlc_ssh_show_802.11a.textfsm
-rw-r--r--. 1 niroshen niroshen  4795 Aug 25 14:44 cisco_wlc_ssh_show_802.11a_cleanair_config.textfsm
-rw-r--r--. 1 niroshen niroshen  1683 Aug 25 14:44 cisco_wlc_ssh_show_advanced_802.11a_channel.textfsm
-rw-r--r--. 1 niroshen niroshen  2729 Aug 25 14:44 cisco_wlc_ssh_show_ap_config_general.textfsm
-rw-r--r--. 1 niroshen niroshen   614 Aug 25 14:44 cisco_wlc_ssh_show_ap_image_all.textfsm
-rw-r--r--. 1 niroshen niroshen  1166 Aug 25 14:44 cisco_wlc_ssh_show_ap_summary.textfsm
-rw-r--r--. 1 niroshen niroshen   780 Aug 25 14:44 cisco_wlc_ssh_show_band-select.textfsm
-rw-r--r--. 1 niroshen niroshen   215 Aug 25 14:44 cisco_wlc_ssh_show_boot.textfsm
-rw-r--r--. 1 niroshen niroshen   679 Aug 25 14:44 cisco_wlc_ssh_show_cdp_neighbors_detail.textfsm
-rw-r--r--. 1 niroshen niroshen  1435 Aug 25 14:44 cisco_wlc_ssh_show_client_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   292 Aug 25 14:44 cisco_wlc_ssh_show_exclusionlist.textfsm
-rw-r--r--. 1 niroshen niroshen   355 Aug 25 14:44 cisco_wlc_ssh_show_flexconnect_group_summary.textfsm
-rw-r--r--. 1 niroshen niroshen  1549 Aug 25 14:44 cisco_wlc_ssh_show_interface_detailed_id.textfsm
-rw-r--r--. 1 niroshen niroshen   347 Aug 25 14:44 cisco_wlc_ssh_show_interface_group_summary.textfsm
-rw-r--r--. 1 niroshen niroshen   492 Aug 25 14:44 cisco_wlc_ssh_show_interface_summary.textfsm
-rw-r--r--. 1 niroshen niroshen   428 Aug 25 14:44 cisco_wlc_ssh_show_inventory.textfsm
-rw-r--r--. 1 niroshen niroshen   475 Aug 25 14:44 cisco_wlc_ssh_show_mobility_anchor.textfsm
-rw-r--r--. 1 niroshen niroshen   749 Aug 25 14:44 cisco_wlc_ssh_show_mobility_sum.textfsm
-rw-r--r--. 1 niroshen niroshen   655 Aug 25 14:44 cisco_wlc_ssh_show_port_summary.textfsm
-rw-r--r--. 1 niroshen niroshen  2911 Aug 25 14:44 cisco_wlc_ssh_show_radius_summary.textfsm
-rw-r--r--. 1 niroshen niroshen   842 Aug 25 14:44 cisco_wlc_ssh_show_redundancy_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   970 Aug 25 14:44 cisco_wlc_ssh_show_redundancy_summary.textfsm
-rw-r--r--. 1 niroshen niroshen   431 Aug 25 14:44 cisco_wlc_ssh_show_rf-profile_summary.textfsm
-rw-r--r--. 1 niroshen niroshen   997 Aug 25 14:44 cisco_wlc_ssh_show_stats_port_summary.textfsm
-rw-r--r--. 1 niroshen niroshen  1238 Aug 25 14:44 cisco_wlc_ssh_show_sysinfo.textfsm
-rw-r--r--. 1 niroshen niroshen  1450 Aug 25 14:44 cisco_wlc_ssh_show_tacacs_summary.textfsm
-rw-r--r--. 1 niroshen niroshen   906 Aug 25 14:44 cisco_wlc_ssh_show_time.textfsm
-rw-r--r--. 1 niroshen niroshen   420 Aug 25 14:44 cisco_wlc_ssh_show_wlan_sum.textfsm
-rw-r--r--. 1 niroshen niroshen  6223 Aug 25 14:44 cisco_xr_admin_show_controller_fabric_health.textfsm
-rw-r--r--. 1 niroshen niroshen  1379 Aug 25 14:44 cisco_xr_admin_show_environment_fan.textfsm
-rw-r--r--. 1 niroshen niroshen   309 Aug 25 14:44 cisco_xr_admin_show_environment_power.textfsm
-rw-r--r--. 1 niroshen niroshen   418 Aug 25 14:44 cisco_xr_admin_show_inventory.textfsm
-rw-r--r--. 1 niroshen niroshen   539 Aug 25 14:44 cisco_xr_admin_show_platform.textfsm
-rw-r--r--. 1 niroshen niroshen   425 Aug 25 14:44 cisco_xr_admin_show_vm.textfsm
-rw-r--r--. 1 niroshen niroshen   541 Aug 25 14:44 cisco_xr_dir.textfsm
-rw-r--r--. 1 niroshen niroshen   926 Aug 25 14:44 cisco_xr_ping.textfsm
-rw-r--r--. 1 niroshen niroshen   537 Aug 25 14:44 cisco_xr_show_arp.textfsm
-rw-r--r--. 1 niroshen niroshen   838 Aug 25 14:44 cisco_xr_show_asic-errors_all_location.textfsm
-rw-r--r--. 1 niroshen niroshen   179 Aug 25 14:44 cisco_xr_show_bfd_sessions.textfsm
-rw-r--r--. 1 niroshen niroshen  1905 Aug 25 14:44 cisco_xr_show_bgp.textfsm
-rw-r--r--. 1 niroshen niroshen   725 Aug 25 14:44 cisco_xr_show_bgp_instance_all_summary.textfsm
-rw-r--r--. 1 niroshen niroshen  5397 Aug 25 14:44 cisco_xr_show_bgp_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen   859 Aug 25 14:44 cisco_xr_show_bgp_vrf_all_ipv4_unicast_summary.textfsm
-rw-r--r--. 1 niroshen niroshen   652 Aug 25 14:44 cisco_xr_show_bgp_vrf_all_neighbors_advertised-routes.textfsm
-rw-r--r--. 1 niroshen niroshen   587 Aug 25 14:44 cisco_xr_show_cdp_neighbors_detail.textfsm
-rw-r--r--. 1 niroshen niroshen  1544 Aug 25 14:44 cisco_xr_show_cef_drops_location.textfsm
-rw-r--r--. 1 niroshen niroshen   337 Aug 25 14:44 cisco_xr_show_configuration_commit_list.textfsm
-rw-r--r--. 1 niroshen niroshen   347 Aug 25 14:44 cisco_xr_show_controller_fabric_plane_all.textfsm
-rw-r--r--. 1 niroshen niroshen  2208 Aug 25 14:44 cisco_xr_show_controllers_HundredGigabitEthernet.textfsm
-rw-r--r--. 1 niroshen niroshen  2281 Aug 25 14:44 cisco_xr_show_controllers_all_phy.textfsm
-rw-r--r--. 1 niroshen niroshen  2823 Aug 25 14:44 cisco_xr_show_controllers_fabric_fia_drops_egress_location.textfsm
-rw-r--r--. 1 niroshen niroshen  1961 Aug 25 14:44 cisco_xr_show_controllers_fabric_fia_drops_ingress_location.textfsm
-rw-r--r--. 1 niroshen niroshen   426 Aug 25 14:44 cisco_xr_show_controllers_fabric_fia_errors_egress_location.textfsm
-rw-r--r--. 1 niroshen niroshen  1406 Aug 25 14:44 cisco_xr_show_controllers_fabric_fia_errors_ingress_location.textfsm
-rw-r--r--. 1 niroshen niroshen  4937 Aug 25 14:44 cisco_xr_show_controllers_hundredgige_all.textfsm
-rw-r--r--. 1 niroshen niroshen   288 Aug 25 14:44 cisco_xr_show_dhcp_ipv4_proxy_binding.textfsm
-rw-r--r--. 1 niroshen niroshen  7430 Aug 25 14:44 cisco_xr_show_drops_np_all.textfsm
-rw-r--r--. 1 niroshen niroshen   818 Aug 25 14:44 cisco_xr_show_eigrp_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen  1133 Aug 25 14:44 cisco_xr_show_hsrp.textfsm
-rw-r--r--. 1 niroshen niroshen   665 Aug 25 14:44 cisco_xr_show_install_active.textfsm
-rw-r--r--. 1 niroshen niroshen   268 Aug 25 14:44 cisco_xr_show_interface_brief.textfsm
-rw-r--r--. 1 niroshen niroshen  2302 Aug 25 14:44 cisco_xr_show_interfaces.textfsm
-rw-r--r--. 1 niroshen niroshen   331 Aug 25 14:44 cisco_xr_show_interfaces_description.textfsm
-rw-r--r--. 1 niroshen niroshen   353 Aug 25 14:44 cisco_xr_show_interfaces_summary.textfsm
-rw-r--r--. 1 niroshen niroshen   571 Aug 25 14:44 cisco_xr_show_ip_bgp_summary.textfsm
-rw-r--r--. 1 niroshen niroshen   196 Aug 25 14:44 cisco_xr_show_ip_interface_brief.textfsm
-rw-r--r--. 1 niroshen niroshen  1719 Aug 25 14:44 cisco_xr_show_ip_route.textfsm
-rw-r--r--. 1 niroshen niroshen  2268 Aug 25 14:44 cisco_xr_show_ipv4_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   288 Aug 25 14:44 cisco_xr_show_ipv4_vrf_all_interface_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   431 Aug 25 14:44 cisco_xr_show_ipv6_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen   288 Aug 25 14:44 cisco_xr_show_isis_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen   417 Aug 25 14:44 cisco_xr_show_l2vpn_mac-learning_mac_all_location.textfsm
-rw-r--r--. 1 niroshen niroshen   395 Aug 25 14:44 cisco_xr_show_lldp_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen  1387 Aug 25 14:44 cisco_xr_show_lldp_neighbors_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   694 Aug 25 14:44 cisco_xr_show_lpts_pifib_hardware_police_location.textfsm
-rw-r--r--. 1 niroshen niroshen   398 Aug 25 14:44 cisco_xr_show_mpls_ldp_neighbor_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   362 Aug 25 14:44 cisco_xr_show_ospf_neighbor.textfsm
-rw-r--r--. 1 niroshen niroshen   486 Aug 25 14:44 cisco_xr_show_ospf_vrf_all_interface_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   480 Aug 25 14:44 cisco_xr_show_ospf_vrf_all_neighbor.textfsm
-rw-r--r--. 1 niroshen niroshen   359 Aug 25 14:44 cisco_xr_show_pim_ipv4_group-map.textfsm
-rw-r--r--. 1 niroshen niroshen   488 Aug 25 14:44 cisco_xr_show_pim_ipv4_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   447 Aug 25 14:44 cisco_xr_show_pim_ipv4_neighbor.textfsm
-rw-r--r--. 1 niroshen niroshen   262 Aug 25 14:44 cisco_xr_show_pim_neighbor.textfsm
-rw-r--r--. 1 niroshen niroshen  1074 Aug 25 14:44 cisco_xr_show_platform_summary_location_all.textfsm
-rw-r--r--. 1 niroshen niroshen   205 Aug 25 14:44 cisco_xr_show_processes_cpu.textfsm
-rw-r--r--. 1 niroshen niroshen   187 Aug 25 14:44 cisco_xr_show_redundancy_summary.textfsm
-rw-r--r--. 1 niroshen niroshen   226 Aug 25 14:44 cisco_xr_show_rsvp_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen   205 Aug 25 14:44 cisco_xr_show_running-config_hostname.textfsm
-rw-r--r--. 1 niroshen niroshen  2433 Aug 25 14:44 cisco_xr_show_running-config_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   871 Aug 25 14:44 cisco_xr_show_version.textfsm
-rw-r--r--. 1 niroshen niroshen   339 Aug 25 14:44 cisco_xr_show_version_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   766 Aug 25 14:44 cisco_xr_show_vrf_all_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   322 Aug 25 14:44 dell_force10_show_arp.textfsm
-rw-r--r--. 1 niroshen niroshen   231 Aug 25 14:44 dell_force10_show_ip_interface_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   211 Aug 25 14:44 dell_force10_show_version.textfsm
-rw-r--r--. 1 niroshen niroshen   825 Aug 25 14:44 dell_force10_show_vlan.textfsm
-rw-r--r--. 1 niroshen niroshen   274 Aug 25 14:44 dell_force10_show_vlan_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   295 Aug 25 14:44 dell_powerconnect_show_bridge_address_table.textfsm
-rw-r--r--. 1 niroshen niroshen   195 Aug 25 14:44 dell_powerconnect_show_interfaces_description.textfsm
-rw-r--r--. 1 niroshen niroshen   626 Aug 25 14:44 dell_powerconnect_show_interfaces_status.textfsm
-rw-r--r--. 1 niroshen niroshen   333 Aug 25 14:44 dlink_ds_show_arpentry.textfsm
-rw-r--r--. 1 niroshen niroshen   566 Aug 25 14:44 edgecore_show_interfaces_brief.textfsm
-rw-r--r--. 1 niroshen niroshen  2459 Aug 25 14:44 edgecore_show_interfaces_status.textfsm
-rw-r--r--. 1 niroshen niroshen  5780 Aug 25 14:44 edgecore_show_interfaces_switchport.textfsm
-rw-r--r--. 1 niroshen niroshen   291 Aug 25 14:44 edgecore_show_ip_interface.textfsm
-rw-r--r--. 1 niroshen niroshen  1524 Aug 25 14:44 edgecore_show_system.textfsm
-rw-r--r--. 1 niroshen niroshen   994 Aug 25 14:44 edgecore_show_version.textfsm
-rw-r--r--. 1 niroshen niroshen  2213 Aug 25 14:44 edgecore_show_vlan.textfsm
-rw-r--r--. 1 niroshen niroshen  6492 Aug 25 14:44 eltex_show_interface.textfsm
-rw-r--r--. 1 niroshen niroshen  2168 Aug 25 14:44 eltex_show_interfaces_description.textfsm
-rw-r--r--. 1 niroshen niroshen  2736 Aug 25 14:44 eltex_show_interfaces_status.textfsm
-rw-r--r--. 1 niroshen niroshen  2803 Aug 25 14:44 eltex_show_interfaces_switchport.textfsm
-rw-r--r--. 1 niroshen niroshen  1612 Aug 25 14:44 eltex_show_ip_interface.textfsm
-rw-r--r--. 1 niroshen niroshen  2407 Aug 25 14:44 eltex_show_system.textfsm
-rw-r--r--. 1 niroshen niroshen   431 Aug 25 14:44 eltex_show_system_id.textfsm
-rw-r--r--. 1 niroshen niroshen  1210 Aug 25 14:44 eltex_show_vlan.textfsm
-rw-r--r--. 1 niroshen niroshen   663 Aug 25 14:44 ericsson_ipos_show_arp.textfsm
-rw-r--r--. 1 niroshen niroshen   433 Aug 25 14:44 ericsson_ipos_show_isis_adjacency.textfsm
-rw-r--r--. 1 niroshen niroshen   168 Aug 25 14:44 ericsson_ipos_show_version.textfsm
-rw-r--r--. 1 niroshen niroshen   580 Aug 25 14:44 extreme_exos_show_fdb.textfsm
-rw-r--r--. 1 niroshen niroshen   913 Aug 25 14:44 extreme_exos_show_iparp.textfsm
-rw-r--r--. 1 niroshen niroshen  2844 Aug 25 14:44 extreme_exos_show_ipconfig.textfsm
-rw-r--r--. 1 niroshen niroshen   454 Aug 25 14:44 extreme_exos_show_ports_description.textfsm
-rw-r--r--. 1 niroshen niroshen   713 Aug 25 14:44 extreme_exos_show_ports_information.textfsm
-rw-r--r--. 1 niroshen niroshen  1514 Aug 25 14:44 extreme_exos_show_ports_information_detail.textfsm
-rw-r--r--. 1 niroshen niroshen  1371 Aug 25 14:44 extreme_exos_show_sharing.textfsm
-rw-r--r--. 1 niroshen niroshen   448 Aug 25 14:44 extreme_exos_show_vlan_description.textfsm
-rw-r--r--. 1 niroshen niroshen   191 Aug 25 14:44 extreme_slxos_show_clock.textfsm
-rw-r--r--. 1 niroshen niroshen   366 Aug 25 14:44 extreme_slxos_show_ip_interface_brief.textfsm
-rw-r--r--. 1 niroshen niroshen  4767 Aug 25 14:44 fortinet_diagnose_lldprx_port_neighbor_details_port-name.textfsm
-rw-r--r--. 1 niroshen niroshen  1049 Aug 25 14:44 fortinet_diagnose_sys_top.textfsm
-rw-r--r--. 1 niroshen niroshen   155 Aug 25 14:44 fortinet_execute_date.textfsm
-rw-r--r--. 1 niroshen niroshen   958 Aug 25 14:44 fortinet_execute_dhcp_lease-list.textfsm
-rw-r--r--. 1 niroshen niroshen   556 Aug 25 14:44 fortinet_execute_log_display.textfsm
-rw-r--r--. 1 niroshen niroshen   859 Aug 25 14:44 fortinet_execute_ping.textfsm
-rw-r--r--. 1 niroshen niroshen   238 Aug 25 14:44 fortinet_execute_time.textfsm
-rw-r--r--. 1 niroshen niroshen   464 Aug 25 14:44 fortinet_execute_traceroute.textfsm
-rw-r--r--. 1 niroshen niroshen  1599 Aug 25 14:44 fortinet_fnsysctl_ifconfig.textfsm
-rw-r--r--. 1 niroshen niroshen   124 Aug 25 14:44 fortinet_get_hardware_nic.textfsm
-rw-r--r--. 1 niroshen niroshen  2169 Aug 25 14:44 fortinet_get_hardware_nic_nic-name.textfsm
-rw-r--r--. 1 niroshen niroshen  2957 Aug 25 14:44 fortinet_get_router_info_bgp_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen   574 Aug 25 14:44 fortinet_get_router_info_bgp_summary.textfsm
-rw-r--r--. 1 niroshen niroshen  1668 Aug 25 14:44 fortinet_get_router_info_ospf_status.textfsm
-rw-r--r--. 1 niroshen niroshen  1096 Aug 25 14:44 fortinet_get_router_info_routing-table_all.textfsm
-rw-r--r--. 1 niroshen niroshen   256 Aug 25 14:44 fortinet_get_system_arp.textfsm
-rw-r--r--. 1 niroshen niroshen  2214 Aug 25 14:44 fortinet_get_system_ha_status.textfsm
-rw-r--r--. 1 niroshen niroshen  6606 Aug 25 14:44 fortinet_get_system_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   901 Aug 25 14:44 fortinet_get_system_interface_physical.textfsm
-rw-r--r--. 1 niroshen niroshen  3333 Aug 25 14:44 fortinet_get_system_status.textfsm
-rw-r--r--. 1 niroshen niroshen   950 Aug 25 14:44 fsas_sir_show_ether.textfsm
-rw-r--r--. 1 niroshen niroshen   596 Aug 25 14:44 fsas_sir_show_ip_ospf_neighbor.textfsm
-rw-r--r--. 1 niroshen niroshen   359 Aug 25 14:44 fsas_sir_show_ip_route.textfsm
-rw-r--r--. 1 niroshen niroshen   861 Aug 25 14:44 fsas_sir_show_system_information.textfsm
-rw-r--r--. 1 niroshen niroshen   362 Aug 25 14:44 fsas_sir_show_vlan.textfsm
-rw-r--r--. 1 niroshen niroshen   248 Aug 25 14:44 hp_comware_display_arp.textfsm
-rw-r--r--. 1 niroshen niroshen   811 Aug 25 14:44 hp_comware_display_bgp_peer_ipv4.textfsm
-rw-r--r--. 1 niroshen niroshen   200 Aug 25 14:44 hp_comware_display_clock.textfsm
-rw-r--r--. 1 niroshen niroshen   519 Aug 25 14:44 hp_comware_display_counters_bound_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   927 Aug 25 14:44 hp_comware_display_device_manuinfo.textfsm
-rw-r--r--. 1 niroshen niroshen  8936 Aug 25 14:44 hp_comware_display_interface.textfsm
-rw-r--r--. 1 niroshen niroshen  1201 Aug 25 14:44 hp_comware_display_interface_brief.textfsm
-rw-r--r--. 1 niroshen niroshen  1594 Aug 25 14:44 hp_comware_display_ip_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   634 Aug 25 14:44 hp_comware_display_ip_routing-table.textfsm
-rw-r--r--. 1 niroshen niroshen   195 Aug 25 14:44 hp_comware_display_ip_vpn-instance.textfsm
-rw-r--r--. 1 niroshen niroshen  5480 Aug 25 14:44 hp_comware_display_ip_vpn-instance_instance-name.textfsm
-rw-r--r--. 1 niroshen niroshen  1471 Aug 25 14:44 hp_comware_display_link-aggregation_member-port.textfsm
-rw-r--r--. 1 niroshen niroshen   777 Aug 25 14:44 hp_comware_display_link-aggregation_verbose.textfsm
-rw-r--r--. 1 niroshen niroshen   662 Aug 25 14:44 hp_comware_display_lldp_neighbor-information_list.textfsm
-rw-r--r--. 1 niroshen niroshen   968 Aug 25 14:44 hp_comware_display_lldp_neighbor-information_verbose.textfsm
-rw-r--r--. 1 niroshen niroshen   195 Aug 25 14:44 hp_comware_display_mac-address.textfsm
-rw-r--r--. 1 niroshen niroshen   406 Aug 25 14:44 hp_comware_display_route-policy.textfsm
-rw-r--r--. 1 niroshen niroshen   742 Aug 25 14:44 hp_comware_display_vlan_all.textfsm
-rw-r--r--. 1 niroshen niroshen   116 Aug 25 14:44 hp_comware_display_vlan_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   343 Aug 25 14:44 hp_procurve_show_arp.textfsm
-rw-r--r--. 1 niroshen niroshen   612 Aug 25 14:44 hp_procurve_show_cdp_neighbors_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   710 Aug 25 14:44 hp_procurve_show_interfaces.textfsm
-rw-r--r--. 1 niroshen niroshen  1029 Aug 25 14:44 hp_procurve_show_interfaces_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   816 Aug 25 14:44 hp_procurve_show_interfaces_status.textfsm
-rw-r--r--. 1 niroshen niroshen   622 Aug 25 14:44 hp_procurve_show_ip.textfsm
-rw-r--r--. 1 niroshen niroshen   383 Aug 25 14:44 hp_procurve_show_ip_route.textfsm
-rw-r--r--. 1 niroshen niroshen  1226 Aug 25 14:44 hp_procurve_show_lldp_info_local-device.textfsm
-rw-r--r--. 1 niroshen niroshen   705 Aug 25 14:44 hp_procurve_show_lldp_info_remote-device.textfsm
-rw-r--r--. 1 niroshen niroshen  1720 Aug 25 14:44 hp_procurve_show_lldp_info_remote-device_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   252 Aug 25 14:44 hp_procurve_show_mac-address.textfsm
-rw-r--r--. 1 niroshen niroshen   453 Aug 25 14:44 hp_procurve_show_port-security.textfsm
-rw-r--r--. 1 niroshen niroshen  2118 Aug 25 14:44 hp_procurve_show_system.textfsm
-rw-r--r--. 1 niroshen niroshen   385 Aug 25 14:44 hp_procurve_show_tech_buffers.textfsm
-rw-r--r--. 1 niroshen niroshen   407 Aug 25 14:44 hp_procurve_show_trunks.textfsm
-rw-r--r--. 1 niroshen niroshen   577 Aug 25 14:44 hp_procurve_show_version.textfsm
-rw-r--r--. 1 niroshen niroshen   300 Aug 25 14:44 hp_procurve_show_vlans.textfsm
-rw-r--r--. 1 niroshen niroshen  1597 Aug 25 14:44 hp_procurve_show_vsf_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   120 Aug 25 14:44 huawei_ont_display_access_mode.textfsm
-rw-r--r--. 1 niroshen niroshen   116 Aug 25 14:44 huawei_ont_display_boardItem.textfsm
-rw-r--r--. 1 niroshen niroshen   911 Aug 25 14:44 huawei_ont_display_deviceInfo.textfsm
-rw-r--r--. 1 niroshen niroshen   199 Aug 25 14:44 huawei_ont_display_epon_ont_info.textfsm
-rw-r--r--. 1 niroshen niroshen   148 Aug 25 14:44 huawei_ont_display_flashlock_status.textfsm
-rw-r--r--. 1 niroshen niroshen   377 Aug 25 14:44 huawei_ont_display_inner_version.textfsm
-rw-r--r--. 1 niroshen niroshen   112 Aug 25 14:44 huawei_ont_display_lanmac.textfsm
-rw-r--r--. 1 niroshen niroshen   449 Aug 25 14:44 huawei_ont_display_log_info.textfsm
-rw-r--r--. 1 niroshen niroshen   236 Aug 25 14:44 huawei_ont_display_macaddress.textfsm
-rw-r--r--. 1 niroshen niroshen   123 Aug 25 14:44 huawei_ont_display_machineItem.textfsm
-rw-r--r--. 1 niroshen niroshen   571 Aug 25 14:44 huawei_ont_display_memory_info.textfsm
-rw-r--r--. 1 niroshen niroshen  1131 Aug 25 14:44 huawei_ont_display_optic.textfsm
-rw-r--r--. 1 niroshen niroshen   116 Aug 25 14:44 huawei_ont_display_optmode.textfsm
-rw-r--r--. 1 niroshen niroshen   795 Aug 25 14:44 huawei_ont_display_port_statistics_portid_0.textfsm
-rw-r--r--. 1 niroshen niroshen  2145 Aug 25 14:44 huawei_ont_display_portstatistics_portnum_0.textfsm
-rw-r--r--. 1 niroshen niroshen   367 Aug 25 14:44 huawei_ont_display_pppoe_em_result.textfsm
-rw-r--r--. 1 niroshen niroshen  1415 Aug 25 14:44 huawei_ont_display_productmac.textfsm
-rw-r--r--. 1 niroshen niroshen   169 Aug 25 14:44 huawei_ont_display_rf_config.textfsm
-rw-r--r--. 1 niroshen niroshen   112 Aug 25 14:44 huawei_ont_display_sn.textfsm
-rw-r--r--. 1 niroshen niroshen   540 Aug 25 14:44 huawei_ont_display_swm_bootstate.textfsm
-rw-r--r--. 1 niroshen niroshen   275 Aug 25 14:44 huawei_ont_display_swm_state.textfsm
-rw-r--r--. 1 niroshen niroshen   323 Aug 25 14:44 huawei_ont_display_sysinfo.textfsm
-rw-r--r--. 1 niroshen niroshen   108 Aug 25 14:44 huawei_ont_display_timeout.textfsm
-rw-r--r--. 1 niroshen niroshen   435 Aug 25 14:44 huawei_ont_display_version.textfsm
-rw-r--r--. 1 niroshen niroshen   137 Aug 25 14:44 huawei_ont_display_wanmac.textfsm
-rw-r--r--. 1 niroshen niroshen  1189 Aug 25 14:44 huawei_ont_display_wifi_information.textfsm
-rw-r--r--. 1 niroshen niroshen   371 Aug 25 14:44 huawei_smartax_display_board.textfsm
-rw-r--r--. 1 niroshen niroshen   212 Aug 25 14:44 huawei_smartax_display_board_serial-number.textfsm
-rw-r--r--. 1 niroshen niroshen    98 Aug 25 14:44 huawei_smartax_display_cpu.textfsm
-rw-r--r--. 1 niroshen niroshen   909 Aug 25 14:44 huawei_smartax_display_location.textfsm
-rw-r--r--. 1 niroshen niroshen   618 Aug 25 14:44 huawei_smartax_display_location_aaaa-aaaa-aaaa_ont.textfsm
-rw-r--r--. 1 niroshen niroshen   703 Aug 25 14:44 huawei_smartax_display_mac-address.textfsm
-rw-r--r--. 1 niroshen niroshen   434 Aug 25 14:44 huawei_smartax_display_mac-address_ont_0_1_2_0.textfsm
-rw-r--r--. 1 niroshen niroshen   107 Aug 25 14:44 huawei_smartax_display_mem.textfsm
-rw-r--r--. 1 niroshen niroshen   259 Aug 25 14:44 huawei_smartax_display_ont-lineprofile_gpon_all.textfsm
-rw-r--r--. 1 niroshen niroshen   262 Aug 25 14:44 huawei_smartax_display_ont-srvprofile_gpon_all.textfsm
-rw-r--r--. 1 niroshen niroshen  1109 Aug 25 14:44 huawei_smartax_display_ont_autofind.textfsm
-rw-r--r--. 1 niroshen niroshen  2951 Aug 25 14:44 huawei_smartax_display_ont_capability_all.textfsm
-rw-r--r--. 1 niroshen niroshen   597 Aug 25 14:44 huawei_smartax_display_ont_gemport_0_ontid_0.textfsm
-rw-r--r--. 1 niroshen niroshen  8531 Aug 25 14:44 huawei_smartax_display_ont_info_0_1.textfsm
-rw-r--r--. 1 niroshen niroshen  1045 Aug 25 14:44 huawei_smartax_display_ont_info_0_1_2.textfsm
-rw-r--r--. 1 niroshen niroshen   864 Aug 25 14:44 huawei_smartax_display_ont_info_description.textfsm
-rw-r--r--. 1 niroshen niroshen   808 Aug 25 14:44 huawei_smartax_display_ont_info_summary_ont.textfsm
-rw-r--r--. 1 niroshen niroshen   866 Aug 25 14:44 huawei_smartax_display_ont_info_summary_sn.textfsm
-rw-r--r--. 1 niroshen niroshen   504 Aug 25 14:44 huawei_smartax_display_ont_optical-info_0_all.textfsm
-rw-r--r--. 1 niroshen niroshen   445 Aug 25 14:44 huawei_smartax_display_ont_port_state_0_1_eth-port.textfsm
-rw-r--r--. 1 niroshen niroshen   869 Aug 25 14:44 huawei_smartax_display_ont_port_vlan_0_1_byport_eth_0.textfsm
-rw-r--r--. 1 niroshen niroshen   501 Aug 25 14:44 huawei_smartax_display_ont_port_vlan_0_1_byvlan_0.textfsm
-rw-r--r--. 1 niroshen niroshen   255 Aug 25 14:44 huawei_smartax_display_ont_snmp-profile_0_all.textfsm
-rw-r--r--. 1 niroshen niroshen   542 Aug 25 14:44 huawei_smartax_display_ont_version_summary_0.textfsm
-rw-r--r--. 1 niroshen niroshen  3455 Aug 25 14:44 huawei_smartax_display_ont_wan-info_0_1_2_0.textfsm
-rw-r--r--. 1 niroshen niroshen   852 Aug 25 14:44 huawei_smartax_display_ont_wlan-info_0_1_2_0.textfsm
-rw-r--r--. 1 niroshen niroshen  2239 Aug 25 14:44 huawei_smartax_display_ont_wlan-status_0_1.textfsm
-rw-r--r--. 1 niroshen niroshen  2249 Aug 25 14:44 huawei_smartax_display_port_info.textfsm
-rw-r--r--. 1 niroshen niroshen   707 Aug 25 14:44 huawei_smartax_display_service-port_all.textfsm
-rw-r--r--. 1 niroshen niroshen   375 Aug 25 14:44 huawei_smartax_display_sysman_service_state.textfsm
-rw-r--r--. 1 niroshen niroshen   201 Aug 25 14:44 huawei_smartax_display_sysuptime.textfsm
-rw-r--r--. 1 niroshen niroshen   246 Aug 25 14:44 huawei_smartax_display_temperature.textfsm
-rw-r--r--. 1 niroshen niroshen  1043 Aug 25 14:44 huawei_smartax_display_version.textfsm
-rw-r--r--. 1 niroshen niroshen   277 Aug 25 14:44 huawei_smartax_ont_add.textfsm
-rw-r--r--. 1 niroshen niroshen   170 Aug 25 14:44 huawei_smartax_port_vlan.textfsm
-rw-r--r--. 1 niroshen niroshen   430 Aug 25 14:44 huawei_vrp_dir.textfsm
-rw-r--r--. 1 niroshen niroshen  1392 Aug 25 14:44 huawei_vrp_display_acl_all.textfsm
-rw-r--r--. 1 niroshen niroshen   821 Aug 25 14:44 huawei_vrp_display_ap_all.textfsm
-rw-r--r--. 1 niroshen niroshen   530 Aug 25 14:44 huawei_vrp_display_arp_all.textfsm
-rw-r--r--. 1 niroshen niroshen   500 Aug 25 14:44 huawei_vrp_display_arp_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   545 Aug 25 14:44 huawei_vrp_display_bgp_peer.textfsm
-rw-r--r--. 1 niroshen niroshen   821 Aug 25 14:44 huawei_vrp_display_device.textfsm
-rw-r--r--. 1 niroshen niroshen  2283 Aug 25 14:44 huawei_vrp_display_eth-trunk.textfsm
-rw-r--r--. 1 niroshen niroshen  1309 Aug 25 14:44 huawei_vrp_display_http_server.textfsm
-rw-r--r--. 1 niroshen niroshen  4745 Aug 25 14:44 huawei_vrp_display_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   957 Aug 25 14:44 huawei_vrp_display_interface_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   379 Aug 25 14:44 huawei_vrp_display_interface_description.textfsm
-rw-r--r--. 1 niroshen niroshen  2065 Aug 25 14:44 huawei_vrp_display_ip_routing-table_verbose.textfsm
-rw-r--r--. 1 niroshen niroshen   246 Aug 25 14:44 huawei_vrp_display_ip_vpn-instance.textfsm
-rw-r--r--. 1 niroshen niroshen   346 Aug 25 14:44 huawei_vrp_display_ip_vpn-instance_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   857 Aug 25 14:44 huawei_vrp_display_ipv6_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen   480 Aug 25 14:44 huawei_vrp_display_isis_peer.textfsm
-rw-r--r--. 1 niroshen niroshen  2038 Aug 25 14:44 huawei_vrp_display_license_verbose.textfsm
-rw-r--r--. 1 niroshen niroshen  9695 Aug 25 14:44 huawei_vrp_display_lldp_neighbor.textfsm
-rw-r--r--. 1 niroshen niroshen   409 Aug 25 14:44 huawei_vrp_display_mac-address.textfsm
-rw-r--r--. 1 niroshen niroshen   814 Aug 25 14:44 huawei_vrp_display_module-information_verbose.textfsm
-rw-r--r--. 1 niroshen niroshen   440 Aug 25 14:44 huawei_vrp_display_mpls_te_tunnel.textfsm
-rw-r--r--. 1 niroshen niroshen   713 Aug 25 14:44 huawei_vrp_display_nat_server.textfsm
-rw-r--r--. 1 niroshen niroshen   948 Aug 25 14:44 huawei_vrp_display_ntp_status.textfsm
-rw-r--r--. 1 niroshen niroshen   281 Aug 25 14:44 huawei_vrp_display_patch-information.textfsm
-rw-r--r--. 1 niroshen niroshen  7811 Aug 25 14:44 huawei_vrp_display_port_vlan.textfsm
-rw-r--r--. 1 niroshen niroshen   193 Aug 25 14:44 huawei_vrp_display_service-set_all.textfsm
-rw-r--r--. 1 niroshen niroshen  1084 Aug 25 14:44 huawei_vrp_display_service-set_id_id.textfsm
-rw-r--r--. 1 niroshen niroshen    96 Aug 25 14:44 huawei_vrp_display_sn_license.textfsm
-rw-r--r--. 1 niroshen niroshen   424 Aug 25 14:44 huawei_vrp_display_snmp-agent_community_read.textfsm
-rw-r--r--. 1 niroshen niroshen  1366 Aug 25 14:44 huawei_vrp_display_startup.textfsm
-rw-r--r--. 1 niroshen niroshen   546 Aug 25 14:44 huawei_vrp_display_telnet_server_status.textfsm
-rw-r--r--. 1 niroshen niroshen   390 Aug 25 14:44 huawei_vrp_display_temperature.textfsm
-rw-r--r--. 1 niroshen niroshen   522 Aug 25 14:44 huawei_vrp_display_traffic-filter_applied-record.textfsm
-rw-r--r--. 1 niroshen niroshen   528 Aug 25 14:44 huawei_vrp_display_version.textfsm
-rw-r--r--. 1 niroshen niroshen  2015 Aug 25 14:44 huawei_vrp_display_vlan.textfsm
-rw-r--r--. 1 niroshen niroshen  2939 Aug 25 14:44 huawei_vrp_display_vlan_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   903 Aug 25 14:44 huawei_vrp_virtual-cable-test.textfsm
-rw-r--r--. 1 niroshen niroshen 90079 Aug 25 14:44 index
-rw-r--r--. 1 niroshen niroshen   562 Aug 25 14:44 ipinfusion_ocnos_show_lldp_table.textfsm
-rw-r--r--. 1 niroshen niroshen   319 Aug 25 14:44 juniper_junos_show_arp_no-resolve.textfsm
-rw-r--r--. 1 niroshen niroshen   674 Aug 25 14:44 juniper_junos_show_bgp_summary.textfsm
-rw-r--r--. 1 niroshen niroshen  3195 Aug 25 14:44 juniper_junos_show_chassis_cluster_interfaces.textfsm
-rw-r--r--. 1 niroshen niroshen   803 Aug 25 14:44 juniper_junos_show_chassis_cluster_status.textfsm
-rw-r--r--. 1 niroshen niroshen   341 Aug 25 14:44 juniper_junos_show_chassis_firmware.textfsm
-rw-r--r--. 1 niroshen niroshen  4255 Aug 25 14:44 juniper_junos_show_chassis_hardware.textfsm
-rw-r--r--. 1 niroshen niroshen   576 Aug 25 14:44 juniper_junos_show_ethernet-switching_interfaces.textfsm
-rw-r--r--. 1 niroshen niroshen   586 Aug 25 14:44 juniper_junos_show_ethernet-switching_table.textfsm
-rw-r--r--. 1 niroshen niroshen  1368 Aug 25 14:44 juniper_junos_show_interfaces.textfsm
-rw-r--r--. 1 niroshen niroshen   267 Aug 25 14:44 juniper_junos_show_isis_adjacency.textfsm
-rw-r--r--. 1 niroshen niroshen   603 Aug 25 14:44 juniper_junos_show_lacp_interfaces.textfsm
-rw-r--r--. 1 niroshen niroshen   412 Aug 25 14:44 juniper_junos_show_lldp_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen   298 Aug 25 14:44 juniper_junos_show_ospf_neighbor.textfsm
-rw-r--r--. 1 niroshen niroshen   510 Aug 25 14:44 juniper_junos_show_route_summary.textfsm
-rw-r--r--. 1 niroshen niroshen   653 Aug 25 14:44 juniper_junos_show_rsvp_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   618 Aug 25 14:44 juniper_junos_show_system_configuration_database_usage.textfsm
-rw-r--r--. 1 niroshen niroshen  1963 Aug 25 14:44 juniper_junos_show_system_processes_brief.textfsm
-rw-r--r--. 1 niroshen niroshen  1124 Aug 25 14:44 juniper_junos_show_system_processes_summary.textfsm
-rw-r--r--. 1 niroshen niroshen  1374 Aug 25 14:44 juniper_junos_show_system_uptime.textfsm
-rw-r--r--. 1 niroshen niroshen  4392 Aug 25 14:44 juniper_junos_show_version.textfsm
-rw-r--r--. 1 niroshen niroshen   318 Aug 25 14:44 juniper_junos_show_vlans.textfsm
-rw-r--r--. 1 niroshen niroshen   844 Aug 25 14:44 juniper_screenos_get_route.textfsm
-rw-r--r--. 1 niroshen niroshen   338 Aug 25 14:44 linux_arp_-a.textfsm
-rw-r--r--. 1 niroshen niroshen  3171 Aug 25 14:44 linux_bluetoothctl_show.textfsm
-rw-r--r--. 1 niroshen niroshen  1291 Aug 25 14:44 linux_dmidecode_-t_bios.textfsm
-rw-r--r--. 1 niroshen niroshen  3139 Aug 25 14:44 linux_dmidecode_-t_memory.textfsm
-rw-r--r--. 1 niroshen niroshen  2038 Aug 25 14:44 linux_dmidecode_-t_processor.textfsm
-rw-r--r--. 1 niroshen niroshen  2615 Aug 25 14:44 linux_dmidecode_-t_system.textfsm
-rw-r--r--. 1 niroshen niroshen   919 Aug 25 14:44 linux_ip_address_show.textfsm
-rw-r--r--. 1 niroshen niroshen  1048 Aug 25 14:44 linux_ip_link_show.textfsm
-rw-r--r--. 1 niroshen niroshen   530 Aug 25 14:44 linux_ip_route_show.textfsm
-rw-r--r--. 1 niroshen niroshen   134 Aug 25 14:44 linux_ip_vrf_show.textfsm
-rw-r--r--. 1 niroshen niroshen  1974 Aug 25 14:44 linux_iwconfig.textfsm
-rw-r--r--. 1 niroshen niroshen  2150 Aug 25 14:44 linux_iwlist_wlan0_scanning.textfsm
-rw-r--r--. 1 niroshen niroshen   203 Aug 25 14:44 linux_nmcli_connection_show.textfsm
-rw-r--r--. 1 niroshen niroshen  1013 Aug 25 14:44 linux_pct_config_1.textfsm
-rw-r--r--. 1 niroshen niroshen   190 Aug 25 14:44 linux_pct_list.textfsm
-rw-r--r--. 1 niroshen niroshen   165 Aug 25 14:44 linux_pveversion.textfsm
-rw-r--r--. 1 niroshen niroshen  1826 Aug 25 14:44 linux_qm_config_1.textfsm
-rw-r--r--. 1 niroshen niroshen   274 Aug 25 14:44 linux_qm_list.textfsm
-rw-r--r--. 1 niroshen niroshen  1055 Aug 25 14:44 linux_top.textfsm
-rw-r--r--. 1 niroshen niroshen   252 Aug 25 14:44 linux_vzlist.textfsm
-rw-r--r--. 1 niroshen niroshen  1162 Aug 25 14:44 mikrotik_routeros_interface_bonding_print_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   557 Aug 25 14:44 mikrotik_routeros_interface_bridge_host_print_terse_without-paging.textfsm
-rw-r--r--. 1 niroshen niroshen  2621 Aug 25 14:44 mikrotik_routeros_interface_ethernet_monitor_name_once.textfsm
-rw-r--r--. 1 niroshen niroshen   810 Aug 25 14:44 mikrotik_routeros_interface_ethernet_poe_print_without-paging.textfsm
-rw-r--r--. 1 niroshen niroshen   473 Aug 25 14:44 mikrotik_routeros_interface_ethernet_print.textfsm
-rw-r--r--. 1 niroshen niroshen   550 Aug 25 14:44 mikrotik_routeros_interface_lte_apn_print_terse.textfsm
-rw-r--r--. 1 niroshen niroshen   639 Aug 25 14:44 mikrotik_routeros_interface_print_brief.textfsm
-rw-r--r--. 1 niroshen niroshen  2458 Aug 25 14:44 mikrotik_routeros_interface_print_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   908 Aug 25 14:44 mikrotik_routeros_interface_print_terse_without-paging.textfsm
-rw-r--r--. 1 niroshen niroshen  1163 Aug 25 14:44 mikrotik_routeros_interface_vlan_print_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   968 Aug 25 14:44 mikrotik_routeros_interface_wireguard_peers_print_terse_without-paging.textfsm
-rw-r--r--. 1 niroshen niroshen   319 Aug 25 14:44 mikrotik_routeros_interface_wireguard_print_terse_without-paging.textfsm
-rw-r--r--. 1 niroshen niroshen   328 Aug 25 14:44 mikrotik_routeros_ip_address_export_verbose.textfsm
-rw-r--r--. 1 niroshen niroshen   560 Aug 25 14:44 mikrotik_routeros_ip_address_print.textfsm
-rw-r--r--. 1 niroshen niroshen   548 Aug 25 14:44 mikrotik_routeros_ip_arp_print.textfsm
-rw-r--r--. 1 niroshen niroshen   309 Aug 25 14:44 mikrotik_routeros_ip_arp_print_terse_without-paging.textfsm
-rw-r--r--. 1 niroshen niroshen   442 Aug 25 14:44 mikrotik_routeros_ip_arp_print_without-paging.textfsm
-rw-r--r--. 1 niroshen niroshen   861 Aug 25 14:44 mikrotik_routeros_ip_dhcp-server_lease_print.textfsm
-rw-r--r--. 1 niroshen niroshen  1311 Aug 25 14:44 mikrotik_routeros_ip_dhcp-server_lease_print_terse_without-paging.textfsm
-rw-r--r--. 1 niroshen niroshen   955 Aug 25 14:44 mikrotik_routeros_ip_dhcp-server_lease_print_without-paging.textfsm
-rw-r--r--. 1 niroshen niroshen   219 Aug 25 14:44 mikrotik_routeros_ip_dns_cache_print_terse_without-paging.textfsm
-rw-r--r--. 1 niroshen niroshen   618 Aug 25 14:44 mikrotik_routeros_ip_firewall_address-list_print_terse.textfsm
-rw-r--r--. 1 niroshen niroshen  2883 Aug 25 14:44 mikrotik_routeros_ip_firewall_connection_print_terse_without-paging.textfsm
-rw-r--r--. 1 niroshen niroshen  2499 Aug 25 14:44 mikrotik_routeros_ip_firewall_filter_print_all_without-paging.textfsm
-rw-r--r--. 1 niroshen niroshen  2229 Aug 25 14:44 mikrotik_routeros_ip_firewall_nat_print_all_without-paging.textfsm
-rw-r--r--. 1 niroshen niroshen   366 Aug 25 14:44 mikrotik_routeros_ip_hotspot_ip-binding_print_terse_without-paging.textfsm
-rw-r--r--. 1 niroshen niroshen  1479 Aug 25 14:44 mikrotik_routeros_ip_neighbor_print_detail.textfsm
-rw-r--r--. 1 niroshen niroshen  1205 Aug 25 14:44 mikrotik_routeros_ip_route_print_detail.textfsm
-rw-r--r--. 1 niroshen niroshen   816 Aug 25 14:44 mikrotik_routeros_ip_route_print_terse.textfsm
-rw-r--r--. 1 niroshen niroshen  1329 Aug 25 14:44 mikrotik_routeros_ip_route_print_terse_without-paging.textfsm
-rw-r--r--. 1 niroshen niroshen   436 Aug 25 14:44 mikrotik_routeros_ipv6_neighbor_print_without-paging.textfsm
-rw-r--r--. 1 niroshen niroshen   758 Aug 25 14:44 mikrotik_routeros_log_print_detail_without-paging.textfsm
-rw-r--r--. 1 niroshen niroshen   637 Aug 25 14:44 mikrotik_routeros_ping.textfsm
-rw-r--r--. 1 niroshen niroshen   301 Aug 25 14:44 mikrotik_routeros_routing_bgp_peer_print_status.textfsm
-rw-r--r--. 1 niroshen niroshen  4409 Aug 25 14:44 mikrotik_routeros_routing_bgp_peer_print_status_without-paging.textfsm
-rw-r--r--. 1 niroshen niroshen   749 Aug 25 14:44 mikrotik_routeros_routing_ospf_interface_print_terse.textfsm
-rw-r--r--. 1 niroshen niroshen   307 Aug 25 14:44 mikrotik_routeros_routing_ospf_neighbor_print.textfsm
-rw-r--r--. 1 niroshen niroshen   758 Aug 25 14:44 mikrotik_routeros_routing_ospf_neighbor_print_terse_without-paging.textfsm
-rw-r--r--. 1 niroshen niroshen   483 Aug 25 14:44 mikrotik_routeros_snmp_community_print_without-paging.textfsm
-rw-r--r--. 1 niroshen niroshen   470 Aug 25 14:44 mikrotik_routeros_system_clock_print.textfsm
-rw-r--r--. 1 niroshen niroshen    84 Aug 25 14:44 mikrotik_routeros_system_identity_print.textfsm
-rw-r--r--. 1 niroshen niroshen  1675 Aug 25 14:44 mikrotik_routeros_system_resource_print.textfsm
-rw-r--r--. 1 niroshen niroshen   671 Aug 25 14:44 mikrotik_routeros_system_routerboard_print.textfsm
-rw-r--r--. 1 niroshen niroshen   326 Aug 25 14:44 mikrotik_routeros_tool_profile.textfsm
-rw-r--r--. 1 niroshen niroshen  1620 Aug 25 14:44 mikrotik_routeros_tool_speed-test_address.textfsm
-rw-r--r--. 1 niroshen niroshen   445 Aug 25 14:44 mikrotik_routeros_user_active_print.textfsm
-rw-r--r--. 1 niroshen niroshen   543 Aug 25 14:44 mikrotik_routeros_user_print.textfsm
-rw-r--r--. 1 niroshen niroshen   265 Aug 25 14:44 oneaccess_oneos_cat_bsa_bsaboot.inf.textfsm
-rw-r--r--. 1 niroshen niroshen    68 Aug 25 14:44 oneaccess_oneos_hostname.textfsm
-rw-r--r--. 1 niroshen niroshen   305 Aug 25 14:44 oneaccess_oneos_ls.textfsm
-rw-r--r--. 1 niroshen niroshen  2173 Aug 25 14:44 oneaccess_oneos_show_cellular-radio_context.textfsm
-rw-r--r--. 1 niroshen niroshen  1250 Aug 25 14:44 oneaccess_oneos_show_cellular-radio_equipment.textfsm
-rw-r--r--. 1 niroshen niroshen  1335 Aug 25 14:44 oneaccess_oneos_show_cellular-radio_network.textfsm
-rw-r--r--. 1 niroshen niroshen   515 Aug 25 14:44 oneaccess_oneos_show_helpers.textfsm
-rw-r--r--. 1 niroshen niroshen  5592 Aug 25 14:44 oneaccess_oneos_show_interfaces.textfsm
-rw-r--r--. 1 niroshen niroshen  2531 Aug 25 14:44 oneaccess_oneos_show_ip_access-lists.textfsm
-rw-r--r--. 1 niroshen niroshen   275 Aug 25 14:44 oneaccess_oneos_show_ip_as-path-access-list.textfsm
-rw-r--r--. 1 niroshen niroshen  1321 Aug 25 14:44 oneaccess_oneos_show_ip_bgp_summary.textfsm
-rw-r--r--. 1 niroshen niroshen   385 Aug 25 14:44 oneaccess_oneos_show_ip_interface_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   462 Aug 25 14:44 oneaccess_oneos_show_ip_prefix-list.textfsm
-rw-r--r--. 1 niroshen niroshen   850 Aug 25 14:44 oneaccess_oneos_show_ip_ssh.textfsm
-rw-r--r--. 1 niroshen niroshen   290 Aug 25 14:44 oneaccess_oneos_show_ip_vrf_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   603 Aug 25 14:44 oneaccess_oneos_show_isdn_active.textfsm
-rw-r--r--. 1 niroshen niroshen  2505 Aug 25 14:44 oneaccess_oneos_show_isdn_led-status.textfsm
-rw-r--r--. 1 niroshen niroshen  1623 Aug 25 14:44 oneaccess_oneos_show_isdn_status_all.textfsm
-rw-r--r--. 1 niroshen niroshen  1531 Aug 25 14:44 oneaccess_oneos_show_memory.textfsm
-rw-r--r--. 1 niroshen niroshen  4096 Aug 25 14:44 oneaccess_oneos_show_policy-interface_output.textfsm
-rw-r--r--. 1 niroshen niroshen   805 Aug 25 14:44 oneaccess_oneos_show_product-info-area.textfsm
-rw-r--r--. 1 niroshen niroshen  1048 Aug 25 14:44 oneaccess_oneos_show_reboot_counters.textfsm
-rw-r--r--. 1 niroshen niroshen   301 Aug 25 14:44 oneaccess_oneos_show_route-map.textfsm
-rw-r--r--. 1 niroshen niroshen   390 Aug 25 14:44 oneaccess_oneos_show_running-config_aaa.textfsm
-rw-r--r--. 1 niroshen niroshen  1024 Aug 25 14:44 oneaccess_oneos_show_running-config_bind.textfsm
-rw-r--r--. 1 niroshen niroshen  1143 Aug 25 14:44 oneaccess_oneos_show_running-config_ip_dhcp.textfsm
-rw-r--r--. 1 niroshen niroshen   408 Aug 25 14:44 oneaccess_oneos_show_running-config_ip_route.textfsm
-rw-r--r--. 1 niroshen niroshen   301 Aug 25 14:44 oneaccess_oneos_show_snmp_community.textfsm
-rw-r--r--. 1 niroshen niroshen  1024 Aug 25 14:44 oneaccess_oneos_show_sntp.textfsm
-rw-r--r--. 1 niroshen niroshen   663 Aug 25 14:44 oneaccess_oneos_show_soft-file_info.textfsm
-rw-r--r--. 1 niroshen niroshen   332 Aug 25 14:44 oneaccess_oneos_show_software-image.textfsm
-rw-r--r--. 1 niroshen niroshen  2088 Aug 25 14:44 oneaccess_oneos_show_system_hardware.textfsm
-rw-r--r--. 1 niroshen niroshen  1466 Aug 25 14:44 oneaccess_oneos_show_system_secure-crashlog.textfsm
-rw-r--r--. 1 niroshen niroshen  1252 Aug 25 14:44 oneaccess_oneos_show_system_status.textfsm
-rw-r--r--. 1 niroshen niroshen   454 Aug 25 14:44 oneaccess_oneos_show_tacacs-server.textfsm
-rw-r--r--. 1 niroshen niroshen  1023 Aug 25 14:44 oneaccess_oneos_show_tacacs.textfsm
-rw-r--r--. 1 niroshen niroshen   622 Aug 25 14:44 oneaccess_oneos_show_track_all.textfsm
-rw-r--r--. 1 niroshen niroshen  4768 Aug 25 14:44 oneaccess_oneos_show_transceiver_equipment.textfsm
-rw-r--r--. 1 niroshen niroshen  8591 Aug 25 14:44 oneaccess_oneos_show_voice_dial-peer_voice_voip_all.textfsm
-rw-r--r--. 1 niroshen niroshen  1872 Aug 25 14:44 oneaccess_oneos_show_voice_mos.textfsm
-rw-r--r--. 1 niroshen niroshen  2254 Aug 25 14:44 oneaccess_oneos_show_voice_sip-gateway.textfsm
-rw-r--r--. 1 niroshen niroshen   312 Aug 25 14:44 oneaccess_oneos_show_voice_voice-port_all.textfsm
-rw-r--r--. 1 niroshen niroshen  3771 Aug 25 14:44 oneaccess_oneos_show_voice_voice-port_pri_all.textfsm
-rw-r--r--. 1 niroshen niroshen   664 Aug 25 14:44 oneaccess_oneos_show_voice_voice-port_pri_all_histo.textfsm
-rw-r--r--. 1 niroshen niroshen  2223 Aug 25 14:44 oneaccess_oneos_show_voice_voip-call_active_all.textfsm
-rw-r--r--. 1 niroshen niroshen  2351 Aug 25 14:44 oneaccess_oneos_show_voice_voip-call_any_all.textfsm
-rw-r--r--. 1 niroshen niroshen   929 Aug 25 14:44 oneaccess_oneos_show_vrrp_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   169 Aug 25 14:44 paloalto_panos_debug_swm_status.textfsm
-rw-r--r--. 1 niroshen niroshen   471 Aug 25 14:44 paloalto_panos_request_license_info.textfsm
-rw-r--r--. 1 niroshen niroshen   369 Aug 25 14:44 paloalto_panos_show_arp_all.textfsm
-rw-r--r--. 1 niroshen niroshen   249 Aug 25 14:44 paloalto_panos_show_counter_global.textfsm
-rw-r--r--. 1 niroshen niroshen  1943 Aug 25 14:44 paloalto_panos_show_high-availability_all.textfsm
-rw-r--r--. 1 niroshen niroshen   654 Aug 25 14:44 paloalto_panos_show_high-availability_path-monitoring.textfsm
-rw-r--r--. 1 niroshen niroshen  1397 Aug 25 14:44 paloalto_panos_show_interface_all.textfsm
-rw-r--r--. 1 niroshen niroshen   252 Aug 25 14:44 paloalto_panos_show_interface_hardware.textfsm
-rw-r--r--. 1 niroshen niroshen   333 Aug 25 14:44 paloalto_panos_show_interface_logical.textfsm
-rw-r--r--. 1 niroshen niroshen   964 Aug 25 14:44 paloalto_panos_show_interface_management.textfsm
-rw-r--r--. 1 niroshen niroshen   415 Aug 25 14:44 paloalto_panos_show_jobs_all.textfsm
-rw-r--r--. 1 niroshen niroshen  1427 Aug 25 14:44 paloalto_panos_show_lacp_aggregate-ethernet_all.textfsm
-rw-r--r--. 1 niroshen niroshen  1827 Aug 25 14:44 paloalto_panos_show_lldp_neighbors_all.textfsm
-rw-r--r--. 1 niroshen niroshen   258 Aug 25 14:44 paloalto_panos_show_mac_all.textfsm
-rw-r--r--. 1 niroshen niroshen   802 Aug 25 14:44 paloalto_panos_show_routing_protocol_bgp_summary.textfsm
-rw-r--r--. 1 niroshen niroshen   765 Aug 25 14:44 paloalto_panos_show_routing_resource.textfsm
-rw-r--r--. 1 niroshen niroshen  1194 Aug 25 14:44 paloalto_panos_show_routing_route.textfsm
-rw-r--r--. 1 niroshen niroshen   729 Aug 25 14:44 paloalto_panos_show_running_nat-policy.textfsm
-rw-r--r--. 1 niroshen niroshen   794 Aug 25 14:44 paloalto_panos_show_running_security-policy.textfsm
-rw-r--r--. 1 niroshen niroshen   856 Aug 25 14:44 paloalto_panos_show_system_info.textfsm
-rw-r--r--. 1 niroshen niroshen   975 Aug 25 14:44 paloalto_panos_test_security-policy-match.textfsm
-rw-r--r--. 1 niroshen niroshen   914 Aug 25 14:44 ruckus_fastiron_show_arp.textfsm
-rw-r--r--. 1 niroshen niroshen   740 Aug 25 14:44 ruckus_fastiron_show_interfaces.textfsm
-rw-r--r--. 1 niroshen niroshen   611 Aug 25 14:44 ruckus_fastiron_show_interfaces_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   285 Aug 25 14:44 ruckus_fastiron_show_mac-address.textfsm
-rw-r--r--. 1 niroshen niroshen   263 Aug 25 14:44 ruckus_fastiron_show_media_validation.textfsm
-rw-r--r--. 1 niroshen niroshen  1049 Aug 25 14:44 ruckus_fastiron_show_version.textfsm
-rw-r--r--. 1 niroshen niroshen  2679 Aug 25 14:44 ruckus_fastiron_show_vlan.textfsm
-rw-r--r--. 1 niroshen niroshen   433 Aug 25 14:44 ubiquiti_edgerouter_show_arp.textfsm
-rw-r--r--. 1 niroshen niroshen   404 Aug 25 14:44 ubiquiti_edgerouter_show_dhcp_leases.textfsm
-rw-r--r--. 1 niroshen niroshen   286 Aug 25 14:44 ubiquiti_edgerouter_show_dhcpv6_server_leases.textfsm
-rw-r--r--. 1 niroshen niroshen   324 Aug 25 14:44 ubiquiti_edgerouter_show_interfaces.textfsm
-rw-r--r--. 1 niroshen niroshen   307 Aug 25 14:44 ubiquiti_edgerouter_show_interfaces_ethernet_physical.textfsm
-rw-r--r--. 1 niroshen niroshen  1053 Aug 25 14:44 ubiquiti_edgerouter_show_ip_route.textfsm
-rw-r--r--. 1 niroshen niroshen   269 Aug 25 14:44 ubiquiti_edgerouter_show_ipv6_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen   501 Aug 25 14:44 ubiquiti_edgerouter_show_ipv6_route.textfsm
-rw-r--r--. 1 niroshen niroshen   723 Aug 25 14:44 ubiquiti_edgerouter_show_nat_rules.textfsm
-rw-r--r--. 1 niroshen niroshen   380 Aug 25 14:44 ubiquiti_edgerouter_show_version.textfsm
-rw-r--r--. 1 niroshen niroshen   336 Aug 25 14:44 ubiquiti_edgeswitch_show_arp.textfsm
-rw-r--r--. 1 niroshen niroshen   569 Aug 25 14:44 ubiquiti_edgeswitch_show_version.textfsm
-rw-r--r--. 1 niroshen niroshen   219 Aug 25 14:44 ubiquiti_edgeswitch_show_vlan.textfsm
-rw-r--r--. 1 niroshen niroshen   470 Aug 25 14:44 vmware_nsxv_show_ip_bgp_neighbors.textfsm
-rw-r--r--. 1 niroshen niroshen   307 Aug 25 14:44 vmware_nsxv_show_ip_route.textfsm
-rw-r--r--. 1 niroshen niroshen   303 Aug 25 14:44 vyatta_vyos_show_arp.textfsm
-rw-r--r--. 1 niroshen niroshen   374 Aug 25 14:44 vyatta_vyos_show_interfaces.textfsm
-rw-r--r--. 1 niroshen niroshen   859 Aug 25 14:44 vyatta_vyos_show_ip_bgp_summary.textfsm
-rw-r--r--. 1 niroshen niroshen   263 Aug 25 14:44 watchguard_firebox_show_arp.textfsm
-rw-r--r--. 1 niroshen niroshen  1181 Aug 25 14:44 yamaha_show_environment.textfsm
-rw-r--r--. 1 niroshen niroshen   490 Aug 25 14:44 yamaha_show_ip_route.textfsm
-rw-r--r--. 1 niroshen niroshen   608 Aug 25 14:44 zte_zxros_show_arp.textfsm
-rw-r--r--. 1 niroshen niroshen  1637 Aug 25 14:44 zte_zxros_show_interface.textfsm
-rw-r--r--. 1 niroshen niroshen   467 Aug 25 14:44 zte_zxros_show_interface_brief.textfsm
-rw-r--r--. 1 niroshen niroshen   522 Aug 25 14:44 zte_zxros_show_isis_adjacency.textfsm
-rw-r--r--. 1 niroshen niroshen  3047 Aug 25 14:44 zte_zxros_show_mpls_traffic-eng_tunnels.textfsm
-rw-r--r--. 1 niroshen niroshen   245 Aug 25 14:44 zte_zxros_show_version.textfsm
-rw-r--r--. 1 niroshen niroshen   626 Aug 25 14:44 zyxel_os_cfg_firewall_acl_get.textfsm
-rw-r--r--. 1 niroshen niroshen   402 Aug 25 14:44 zyxel_os_cfg_intf_group_get.textfsm
-rw-r--r--. 1 niroshen niroshen   595 Aug 25 14:44 zyxel_os_cfg_ipalias_get.textfsm
-rw-r--r--. 1 niroshen niroshen   425 Aug 25 14:44 zyxel_os_cfg_lan_get.textfsm
-rw-r--r--. 1 niroshen niroshen   678 Aug 25 14:44 zyxel_os_cfg_lan_get_--Name_name.textfsm
-rw-r--r--. 1 niroshen niroshen   459 Aug 25 14:44 zyxel_os_cfg_lanhosts_get.textfsm
-rw-r--r--. 1 niroshen niroshen   664 Aug 25 14:44 zyxel_os_cfg_nat_addr_map_get.textfsm
-rw-r--r--. 1 niroshen niroshen   751 Aug 25 14:44 zyxel_os_cfg_nat_get.textfsm
-rw-r--r--. 1 niroshen niroshen   629 Aug 25 14:44 zyxel_os_cfg_snmp_get.textfsm
-rw-r--r--. 1 niroshen niroshen   355 Aug 25 14:44 zyxel_os_cfg_static_dhcp_get.textfsm
-rw-r--r--. 1 niroshen niroshen   635 Aug 25 14:44 zyxel_os_cfg_static_route_get.textfsm
-rw-r--r--. 1 niroshen niroshen   539 Aug 25 14:44 zyxel_os_cfg_wlan_get.textfsm
-rw-r--r--. 1 niroshen niroshen   885 Aug 25 14:44 zyxel_os_sys_atsh.textfsm
-rw-r--r--. 1 niroshen niroshen   337 Aug 25 14:44 zyxel_os_zycli_Ethctl_media-type.textfsm
(py3_venv) [niroshen@norn19a templates]$
(py3_venv) [niroshen@norn19a templates]$
(py3_venv) [niroshen@norn19a templates]$ cat cisco_ios_show_ip_arp.textfsm
Value Required PROTOCOL (\S+)
Value Required IP_ADDRESS (\d+\.\d+\.\d+\.\d+)
Value Required AGE (\S+)
Value Required MAC_ADDRESS (\S+)
Value Required TYPE (\S+)
Value INTERFACE (\S+)

Start
  ^Protocol\s+Address\s+Age\s*\(min\)\s+Hardware Addr\s+Type\s+Interface
  ^${PROTOCOL}\s+${IP_ADDRESS}\s+${AGE}\s+${MAC_ADDRESS}\s+${TYPE}\s+${INTERFACE} -> Record
  ^${PROTOCOL}\s+${IP_ADDRESS}\s+${AGE}\s+${MAC_ADDRESS}\s+${TYPE} -> Record
  # Capture time-stamp if vty line has command time-stamping turned on
  ^Load\s+for\s+
  ^Time\s+source\s+is
  ^. -> Error
(py3_venv) [niroshen@norn19a templates]$ ls | grep index
cisco_nxos_show_interface_snmp-ifindex.textfsm
index
(py3_venv) [niroshen@norn19a templates]$ ls -l | grep index
-rw-r--r--. 1 niroshen niroshen   203 Aug 25 14:44 cisco_nxos_show_interface_snmp-ifindex.textfsm
-rw-r--r--. 1 niroshen niroshen 90079 Aug 25 14:44 index
(py3_venv) [niroshen@norn19a templates]$ cd ..
(py3_venv) [niroshen@norn19a ntc_templates]$ cd..
-bash: cd..: command not found
(py3_venv) [niroshen@norn19a ntc_templates]$ cd ..
(py3_venv) [niroshen@norn19a ntc-templates]$ cd ..
(py3_venv) [niroshen@norn19a ~]$ cd kirk-nor-notes/class3
(py3_venv) [niroshen@norn19a class3]$
(py3_venv) [niroshen@norn19a class3]$
(py3_venv) [niroshen@norn19a class3]$ ls
inventory_filtering   my_terminal_logs  netmiko_textfsm  resolution_and_preference_extras
inventory_preference  napalm_getters    nornir_pdb
(py3_venv) [niroshen@norn19a class3]$ cd netmiko_textfsm/
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ ls
config.yaml  test_tfsm.py
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ cat config.yaml
inventory:
  plugin: SimpleInventory
  options:
    host_file: "~/nornir_inventory/hosts.yaml"
    group_file: "~/nornir_inventory/groups.yaml"
    defaults_file: "~/nornir_inventory/defaults.yaml"

logging:
  log_file: nornir.out
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ cat test_tfsm.py
import ipdb  # noqa
from rich import print
from nornir import InitNornir
from nornir_netmiko import netmiko_send_command
from nornir.core.filter import F

nr = InitNornir(config_file="config.yaml")
# ipdb.set_trace()
ios = nr.filter(F(groups__contains="ios"))
results = ios.run(
    task=netmiko_send_command, command_string="show ip int brief", use_textfsm=True
)

print()
print(results["cisco3"][0].result)
print()
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ vi test_tfsm.py
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ python test_tfsm.py

Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0/0   10.220.88.22    YES NVRAM  up                    up
GigabitEthernet0/0/1   unassigned      YES NVRAM  administratively down down
GigabitEthernet0/1/0   unassigned      YES unset  down                  down
GigabitEthernet0/1/1   unassigned      YES unset  down                  down
GigabitEthernet0/1/2   unassigned      YES unset  down                  down
GigabitEthernet0/1/3   unassigned      YES unset  down                  down
Vlan1                  unassigned      YES unset  up                    down

(py3_venv) [niroshen@norn19a netmiko_textfsm]$ vi test_tfsm.py
(py3_venv) [niroshen@norn19a netmiko_textfsm]$
(py3_venv) [niroshen@norn19a netmiko_textfsm]$
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ python test_tfsm.py

[
    {'interface': 'GigabitEthernet0/0/0', 'ip_address': '10.220.88.22', 'status': 'up', 'proto': 'up'},
    {'interface': 'GigabitEthernet0/0/1', 'ip_address': 'unassigned', 'status': 'administratively down', 'proto': 'down'},
    {'interface': 'GigabitEthernet0/1/0', 'ip_address': 'unassigned', 'status': 'down', 'proto': 'down'},
    {'interface': 'GigabitEthernet0/1/1', 'ip_address': 'unassigned', 'status': 'down', 'proto': 'down'},
    {'interface': 'GigabitEthernet0/1/2', 'ip_address': 'unassigned', 'status': 'down', 'proto': 'down'},
    {'interface': 'GigabitEthernet0/1/3', 'ip_address': 'unassigned', 'status': 'down', 'proto': 'down'},
    {'interface': 'Vlan1', 'ip_address': 'unassigned', 'status': 'up', 'proto': 'down'}
]

(py3_venv) [niroshen@norn19a netmiko_textfsm]$ cat test_tfsm.py
import ipdb  # noqa
from rich import print
from nornir import InitNornir
from nornir_netmiko import netmiko_send_command
from nornir.core.filter import F

nr = InitNornir(config_file="config.yaml")
# ipdb.set_trace()
ios = nr.filter(F(groups__contains="ios"))
results = ios.run(
    #task=netmiko_send_command, command_string="show ip int brief"
    task=netmiko_send_command, command_string="show ip int brief", use_textfsm=True
)

print()
print(results["cisco3"][0].result)
print()
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ vi test_tfsm.py
(py3_venv) [niroshen@norn19a netmiko_textfsm]$
(py3_venv) [niroshen@norn19a netmiko_textfsm]$
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ python test_tfsm.py

Traceback (most recent call last):
  File "/home/niroshen/kirk-nor-notes/class3/netmiko_textfsm/test_tfsm.py", line 16, in <module>
    pprint(results["cisco3"][0].result)
    ^^^^^^
NameError: name 'pprint' is not defined. Did you mean: 'print'?
(py3_venv) [niroshen@norn19a netmiko_textfsm]$
(py3_venv) [niroshen@norn19a netmiko_textfsm]$
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ cd ..
(py3_venv) [niroshen@norn19a class3]$ ls
inventory_filtering   my_terminal_logs  netmiko_textfsm  resolution_and_preference_extras
inventory_preference  napalm_getters    nornir_pdb
(py3_venv) [niroshen@norn19a class3]$ cd netmiko_textfsm/
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ ls
config.yaml  nornir.out  test_tfsm.py
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ vi test_tfsm.py
(py3_venv) [niroshen@norn19a netmiko_textfsm]$
(py3_venv) [niroshen@norn19a netmiko_textfsm]$
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ cat test_tfsm.py
import ipdb  # noqa
from rich import print
from nornir import InitNornir
from nornir_netmiko import netmiko_send_command
from nornir.core.filter import F
from pprint import pprint

nr = InitNornir(config_file="config.yaml")
# ipdb.set_trace()
ios = nr.filter(F(groups__contains="ios"))
results = ios.run(
    #task=netmiko_send_command, command_string="show ip int brief"
    task=netmiko_send_command, command_string="show ip int brief", use_textfsm=True
)

print()
pprint(results["cisco3"][0].result)
print()
(py3_venv) [niroshen@norn19a netmiko_textfsm]$
(py3_venv) [niroshen@norn19a netmiko_textfsm]$
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ python test_tfsm.py

[{'interface': 'GigabitEthernet0/0/0',
  'ip_address': '10.220.88.22',
  'proto': 'up',
  'status': 'up'},
 {'interface': 'GigabitEthernet0/0/1',
  'ip_address': 'unassigned',
  'proto': 'down',
  'status': 'administratively down'},
 {'interface': 'GigabitEthernet0/1/0',
  'ip_address': 'unassigned',
  'proto': 'down',
  'status': 'down'},
 {'interface': 'GigabitEthernet0/1/1',
  'ip_address': 'unassigned',
  'proto': 'down',
  'status': 'down'},
 {'interface': 'GigabitEthernet0/1/2',
  'ip_address': 'unassigned',
  'proto': 'down',
  'status': 'down'},
 {'interface': 'GigabitEthernet0/1/3',
  'ip_address': 'unassigned',
  'proto': 'down',
  'status': 'down'},
 {'interface': 'Vlan1',
  'ip_address': 'unassigned',
  'proto': 'down',
  'status': 'up'}]

(py3_venv) [niroshen@norn19a netmiko_textfsm]$ mv ~/ntc-templates/ ~/ntc-template-old
(py3_venv) [niroshen@norn19a netmiko_textfsm]$
(py3_venv) [niroshen@norn19a netmiko_textfsm]$
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ python test_tfsm.py

[{'interface': 'GigabitEthernet0/0/0',
  'ip_address': '10.220.88.22',
  'proto': 'up',
  'status': 'up'},
 {'interface': 'GigabitEthernet0/0/1',
  'ip_address': 'unassigned',
  'proto': 'down',
  'status': 'administratively down'},
 {'interface': 'GigabitEthernet0/1/0',
  'ip_address': 'unassigned',
  'proto': 'down',
  'status': 'down'},
 {'interface': 'GigabitEthernet0/1/1',
  'ip_address': 'unassigned',
  'proto': 'down',
  'status': 'down'},
 {'interface': 'GigabitEthernet0/1/2',
  'ip_address': 'unassigned',
  'proto': 'down',
  'status': 'down'},
 {'interface': 'GigabitEthernet0/1/3',
  'ip_address': 'unassigned',
  'proto': 'down',
  'status': 'down'},
 {'interface': 'Vlan1',
  'ip_address': 'unassigned',
  'proto': 'down',
  'status': 'up'}]

(py3_venv) [niroshen@norn19a netmiko_textfsm]$ ls -l ~
total 64
drwxr-xr-x.  3 niroshen niroshen    37 Aug 25 14:45 VENV
drwxr-xr-x.  3 niroshen niroshen    25 Aug 25 14:45 ansible-extras
-rw-r--r--.  1 niroshen niroshen   925 Aug 25 14:45 ansible-hosts.ini
drwxr-xr-x. 14 niroshen niroshen 16384 Sep  1 11:39 collateral
-rw-r--r--.  1 niroshen niroshen   267 Sep  1 06:57 config.yaml
-rw-r--r--.  1 niroshen niroshen   288 Sep  1 07:27 config2.yaml
-rw-r--r--.  1 niroshen niroshen   323 Aug 25 14:47 config_old.yaml
drwxr-xr-x.  2 niroshen niroshen    43 Sep  1 07:07 inventory
drwxr-xr-x.  6 niroshen niroshen   119 Sep 13 01:07 kirk-nor-notes
drwxr-xr-x.  5 niroshen niroshen 16384 Aug 25 14:44 netmiko_tools
-rw-r--r--.  1 niroshen niroshen     0 Sep  1 06:48 nornir.log
drwxr-xr-x.  2 niroshen niroshen    64 Aug 25 14:47 nornir_inventory
drwxr-xr-x.  4 niroshen niroshen    32 Sep  3 02:29 notes
drwxr-xr-x.  7 niroshen niroshen 16384 Aug 25 14:44 ntc-template-old
drwxr-xr-x.  2 niroshen niroshen    51 Aug 25 14:44 python-libs
drwx------.  2 niroshen niroshen    41 Aug 25 14:46 tmp_ansible
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ ls -l ~/netmiko_tools/
total 32
-rw-r--r--. 1 niroshen niroshen 11357 Aug 25 14:44 LICENSE
-rw-r--r--. 1 niroshen niroshen    55 Aug 25 14:44 MANIFEST.in
-rw-r--r--. 1 niroshen niroshen   438 Aug 25 14:44 README.md
drwxr-xr-x. 2 niroshen niroshen    93 Aug 25 14:44 netmiko_tools
-rw-r--r--. 1 niroshen niroshen    54 Aug 25 14:44 requirements-dev.txt
-rw-r--r--. 1 niroshen niroshen    22 Aug 25 14:44 requirements.txt
-rw-r--r--. 1 niroshen niroshen    96 Aug 25 14:44 setup.cfg
drwxr-xr-x. 2 niroshen niroshen    53 Aug 25 14:44 tests
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ ls -l ~/netmiko_tools/netmiko_tools/
total 24
-rwxr-xr-x. 1 niroshen niroshen 7366 Aug 25 14:44 netmiko-cfg
-rwxr-xr-x. 1 niroshen niroshen 7460 Aug 25 14:44 netmiko-grep
-rwxr-xr-x. 1 niroshen niroshen 7278 Aug 25 14:44 netmiko-show
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ printenv
SHELL=/bin/bash
NETBOX_TOKEN=63aa375e2590159ca3171c5269931043b85d33cf
HISTCONTROL=ignoredups
SYSTEMD_COLORS=false
HISTSIZE=1000
HOSTNAME=norn19a
SSH_AUTH_SOCK=/tmp/ssh-XXXXXXjvCene/agent.144232
SSH_AGENT_PID=144233
PWD=/home/niroshen/kirk-nor-notes/class3/netmiko_textfsm
LOGNAME=niroshen
XDG_SESSION_TYPE=tty
MOTD_SHOWN=pam
HOME=/home/niroshen
LANG=C.UTF-8
LS_COLORS=rs=0:di=01;34:ln=01;36:mh=00:pi=40;33:so=01;35:do=01;35:bd=40;33;01:cd=40;33;01:or=40;31;01:mi=01;37;41:su=37;41:sg=30;43:ca=30;41:tw=30;42:ow=34;42:st=37;44:ex=01;32:*.tar=01;31:*.tgz=01;31:*.arc=01;31:*.arj=01;31:*.taz=01;31:*.lha=01;31:*.lz4=01;31:*.lzh=01;31:*.lzma=01;31:*.tlz=01;31:*.txz=01;31:*.tzo=01;31:*.t7z=01;31:*.zip=01;31:*.z=01;31:*.dz=01;31:*.gz=01;31:*.lrz=01;31:*.lz=01;31:*.lzo=01;31:*.xz=01;31:*.zst=01;31:*.tzst=01;31:*.bz2=01;31:*.bz=01;31:*.tbz=01;31:*.tbz2=01;31:*.tz=01;31:*.deb=01;31:*.rpm=01;31:*.jar=01;31:*.war=01;31:*.ear=01;31:*.sar=01;31:*.rar=01;31:*.alz=01;31:*.ace=01;31:*.zoo=01;31:*.cpio=01;31:*.7z=01;31:*.rz=01;31:*.cab=01;31:*.wim=01;31:*.swm=01;31:*.dwm=01;31:*.esd=01;31:*.jpg=01;35:*.jpeg=01;35:*.mjpg=01;35:*.mjpeg=01;35:*.gif=01;35:*.bmp=01;35:*.pbm=01;35:*.pgm=01;35:*.ppm=01;35:*.tga=01;35:*.xbm=01;35:*.xpm=01;35:*.tif=01;35:*.tiff=01;35:*.png=01;35:*.svg=01;35:*.svgz=01;35:*.mng=01;35:*.pcx=01;35:*.mov=01;35:*.mpg=01;35:*.mpeg=01;35:*.m2v=01;35:*.mkv=01;35:*.webm=01;35:*.webp=01;35:*.ogm=01;35:*.mp4=01;35:*.m4v=01;35:*.mp4v=01;35:*.vob=01;35:*.qt=01;35:*.nuv=01;35:*.wmv=01;35:*.asf=01;35:*.rm=01;35:*.rmvb=01;35:*.flc=01;35:*.avi=01;35:*.fli=01;35:*.flv=01;35:*.gl=01;35:*.dl=01;35:*.xcf=01;35:*.xwd=01;35:*.yuv=01;35:*.cgm=01;35:*.emf=01;35:*.ogv=01;35:*.ogx=01;35:*.aac=01;36:*.au=01;36:*.flac=01;36:*.m4a=01;36:*.mid=01;36:*.midi=01;36:*.mka=01;36:*.mp3=01;36:*.mpc=01;36:*.ogg=01;36:*.ra=01;36:*.wav=01;36:*.oga=01;36:*.opus=01;36:*.spx=01;36:*.xspf=01;36:
VIRTUAL_ENV=/home/niroshen/VENV/py3_venv
SSH_CONNECTION=80.177.207.80 52242 172.30.0.126 22
NORNIR_PASSWORD=88newclass
DJANGO_SETTINGS_MODULE=djproject.settings
XDG_SESSION_CLASS=user
SELINUX_ROLE_REQUESTED=
PYTHONPATH=/home/niroshen/python-libs:/home/niroshen/DJANGOX/djproject/
TERM=xterm
LESSOPEN=||/usr/bin/lesspipe.sh %s
USER=niroshen
SELINUX_USE_CURRENT_RANGE=
SHLVL=1
XDG_SESSION_ID=21
VIRTUAL_ENV_PROMPT=(py3_venv)
XDG_RUNTIME_DIR=/run/user/1005
S_COLORS=auto
PS1=(py3_venv) [\u@\h \W]\$
SSH_CLIENT=80.177.207.80 52242 22
which_declare=declare -f
PATH=/home/niroshen/VENV/py3_venv/bin:/home/niroshen/netmiko_tools/netmiko_tools:/home/niroshen/bin:/usr/local/bin:/usr/bin:/usr/local/sbin:/usr/sbin
SELINUX_LEVEL_REQUESTED=
PYTHONWARNINGS=ignore::Warning
DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/1005/bus
MAIL=/var/spool/mail/niroshen
SSH_TTY=/dev/pts/0
OLDPWD=/home/niroshen/kirk-nor-notes/class3
BASH_FUNC_which%%=() {  ( alias;
 eval ${which_declare} ) | /usr/bin/which --tty-only --read-alias --read-functions --show-tilde --show-dot "$@"
}
_=/usr/bin/printenv
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ printenv | grep TEXT
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ ls -l ~/
total 64
drwxr-xr-x.  3 niroshen niroshen    37 Aug 25 14:45 VENV
drwxr-xr-x.  3 niroshen niroshen    25 Aug 25 14:45 ansible-extras
-rw-r--r--.  1 niroshen niroshen   925 Aug 25 14:45 ansible-hosts.ini
drwxr-xr-x. 14 niroshen niroshen 16384 Sep  1 11:39 collateral
-rw-r--r--.  1 niroshen niroshen   267 Sep  1 06:57 config.yaml
-rw-r--r--.  1 niroshen niroshen   288 Sep  1 07:27 config2.yaml
-rw-r--r--.  1 niroshen niroshen   323 Aug 25 14:47 config_old.yaml
drwxr-xr-x.  2 niroshen niroshen    43 Sep  1 07:07 inventory
drwxr-xr-x.  6 niroshen niroshen   119 Sep 13 01:07 kirk-nor-notes
drwxr-xr-x.  5 niroshen niroshen 16384 Aug 25 14:44 netmiko_tools
-rw-r--r--.  1 niroshen niroshen     0 Sep  1 06:48 nornir.log
drwxr-xr-x.  2 niroshen niroshen    64 Aug 25 14:47 nornir_inventory
drwxr-xr-x.  4 niroshen niroshen    32 Sep  3 02:29 notes
drwxr-xr-x.  7 niroshen niroshen 16384 Aug 25 14:44 ntc-template-old
drwxr-xr-x.  2 niroshen niroshen    51 Aug 25 14:44 python-libs
drwx------.  2 niroshen niroshen    41 Aug 25 14:46 tmp_ansible
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ ls
config.yaml  nornir.out  test_tfsm.py
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ pip list | grep ntc
ntc_templates                9.2.0
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ ls -l ~/python-libs/
total 12
-rw-r--r--. 1 niroshen niroshen  842 Aug 25 14:44 email_helper.py
-rw-r--r--. 1 niroshen niroshen 6819 Aug 25 14:44 snmp_helper.py
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ ls /usr/local/lib/
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ ls
config.yaml  nornir.out  test_tfsm.py
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ ls /usr/local/lib/python3
ls: cannot access '/usr/local/lib/python3': No such file or directory
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ ls /usr/local/
bin  etc  games  include  lib  lib64  libexec  sbin  share  src
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ ls /usr/local/lib
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ ls
config.yaml  nornir.out  test_tfsm.py
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ ls -al ~/
total 200
drwx------. 19 niroshen niroshen 16384 Sep 21 05:59 .
drwxr-xr-x. 12 root     root       162 Sep  3 10:13 ..
drwxr-xr-x.  6 niroshen niroshen    89 Aug 25 14:46 .ansible
-rw-r--r--.  1 niroshen niroshen   513 Aug 25 14:45 .ansible.cfg
-rw-------.  1 niroshen niroshen 13381 Sep 14 06:47 .bash_history
-rw-r--r--.  1 niroshen niroshen    18 Jan 28  2023 .bash_logout
-rw-r--r--.  1 niroshen niroshen   141 Jan 28  2023 .bash_profile
-rw-r--r--.  1 niroshen niroshen   797 Aug 25 14:30 .bashrc
drwxr-xr-x.  4 niroshen niroshen    29 Sep  5 23:05 .cache
-rw-r--r--.  1 niroshen niroshen   334 Feb 18  2025 .emacs
-rw-r--r--.  1 niroshen niroshen    52 Sep  3 02:43 .gitconfig
drwxr-xr-x.  5 niroshen niroshen    67 Aug 31 23:12 .ipython
-rw-------.  1 niroshen niroshen    20 Sep  3 06:56 .lesshst
-rw-------.  1 niroshen niroshen  1196 Aug 25 14:45 .netmiko.yml
-rw-------.  1 niroshen niroshen 28228 Sep 14 06:31 .pdbr_history
-rw-r--r--.  1 niroshen niroshen  9828 Sep 14 06:31 .pdbr_history_ipython
-rw-------.  1 niroshen niroshen  6376 Sep 13 02:08 .python_history
drwx------.  2 niroshen niroshen   104 Sep  3 06:07 .ssh
drwxr-xr-x.  3 niroshen niroshen    20 Aug 25 14:30 .vim
-rw-------.  1 niroshen niroshen 19018 Sep 21 05:56 .viminfo
-rw-r--r--.  1 niroshen niroshen   181 Aug 25 14:30 .vimrc
drwx------.  3 niroshen niroshen    18 Aug 25 14:30 .vscode-server
drwxr-xr-x.  3 niroshen niroshen    37 Aug 25 14:45 VENV
drwxr-xr-x.  3 niroshen niroshen    25 Aug 25 14:45 ansible-extras
-rw-r--r--.  1 niroshen niroshen   925 Aug 25 14:45 ansible-hosts.ini
drwxr-xr-x. 14 niroshen niroshen 16384 Sep  1 11:39 collateral
-rw-r--r--.  1 niroshen niroshen   267 Sep  1 06:57 config.yaml
-rw-r--r--.  1 niroshen niroshen   288 Sep  1 07:27 config2.yaml
-rw-r--r--.  1 niroshen niroshen   323 Aug 25 14:47 config_old.yaml
drwxr-xr-x.  2 niroshen niroshen    43 Sep  1 07:07 inventory
drwxr-xr-x.  6 niroshen niroshen   119 Sep 13 01:07 kirk-nor-notes
drwxr-xr-x.  5 niroshen niroshen 16384 Aug 25 14:44 netmiko_tools
-rw-r--r--.  1 niroshen niroshen     0 Sep  1 06:48 nornir.log
drwxr-xr-x.  2 niroshen niroshen    64 Aug 25 14:47 nornir_inventory
drwxr-xr-x.  4 niroshen niroshen    32 Sep  3 02:29 notes
drwxr-xr-x.  7 niroshen niroshen 16384 Aug 25 14:44 ntc-template-old
drwxr-xr-x.  2 niroshen niroshen    51 Aug 25 14:44 python-libs
drwx------.  2 niroshen niroshen    41 Aug 25 14:46 tmp_ansible
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ ls -al ~/VENV/
total 16
drwxr-xr-x.  3 niroshen niroshen    37 Aug 25 14:45 .
drwx------. 19 niroshen niroshen 16384 Sep 21 05:59 ..
lrwxrwxrwx.  1 niroshen niroshen    28 Aug 25 14:45 ansible -> /home/niroshen/VENV/py3_venv
drwxr-xr-x.  6 niroshen niroshen    87 Aug 25 14:34 py3_venv
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ ls -al ~/VENV/py3_venv/
total 20
drwxr-xr-x. 6 niroshen niroshen    87 Aug 25 14:34 .
drwxr-xr-x. 3 niroshen niroshen    37 Aug 25 14:45 ..
drwxr-xr-x. 3 niroshen niroshen 16384 Aug 25 14:37 bin
drwxr-xr-x. 3 niroshen niroshen    24 Aug 25 14:34 include
drwxr-xr-x. 3 niroshen niroshen    24 Aug 25 14:34 lib
lrwxrwxrwx. 1 niroshen niroshen     3 Aug 25 14:34 lib64 -> lib
-rw-r--r--. 1 niroshen niroshen   171 Aug 25 14:34 pyvenv.cfg
drwxr-xr-x. 3 niroshen niroshen    17 Aug 25 14:34 share
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ ls -al ~/VENV/py3_venv/lib
total 0
drwxr-xr-x. 3 niroshen niroshen 24 Aug 25 14:34 .
drwxr-xr-x. 6 niroshen niroshen 87 Aug 25 14:34 ..
drwxr-xr-x. 3 niroshen niroshen 27 Aug 25 14:34 python3.11
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ ls -al ~/VENV/py3_venv/lib/python3.11/
total 32
drwxr-xr-x.   3 niroshen niroshen    27 Aug 25 14:34 .
drwxr-xr-x.   3 niroshen niroshen    24 Aug 25 14:34 ..
drwxr-xr-x. 372 niroshen niroshen 16384 Aug 25 14:37 site-packages
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ ls -al ~/VENV/py3_venv/lib/python3.11/site-packages/
total 10136
drwxr-xr-x. 372 niroshen niroshen   16384 Aug 25 14:37 .
drwxr-xr-x.   3 niroshen niroshen      27 Aug 25 14:34 ..
-rwxr-xr-x.   1 niroshen niroshen 4511336 Aug 25 14:36 30fcd23745efe32ce681__mypyc.cpython-311-x86_64-linux-gnu.so
drwxr-xr-x.  12 niroshen niroshen   16384 Aug 25 14:37 IPython
-rw-r--r--.   1 niroshen niroshen    1078 Aug 25 14:36 LICENSE
-rw-r--r--.   1 niroshen niroshen    3180 Aug 25 14:34 README.md
drwxr-xr-x.   2 niroshen niroshen   16384 Aug 25 14:37 __pycache__
-rw-r--r--.   1 niroshen niroshen      19 Aug 25 14:36 _black_version.py
-rw-r--r--.   1 niroshen niroshen      13 Aug 25 14:36 _black_version.pyi
-rwxr-xr-x.   1 niroshen niroshen  332496 Aug 25 14:34 _cffi_backend.cpython-311-x86_64-linux-gnu.so
drwxr-xr-x.   3 niroshen niroshen      63 Aug 25 14:34 _distutils_hack
drwxr-xr-x.   9 niroshen niroshen   16384 Aug 25 14:35 _pytest
-rwxr-xr-x.   1 niroshen niroshen 2686568 Aug 25 14:36 _ruamel_yaml.cpython-311-x86_64-linux-gnu.so
drwxr-xr-x.   3 niroshen niroshen      44 Aug 25 14:35 _yaml
drwxr-xr-x.   5 niroshen niroshen     123 Aug 25 14:36 aiofiles
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:36 aiofiles-25.1.0.dist-info
drwxr-xr-x.   3 niroshen niroshen     128 Aug 25 14:36 aiohappyeyeballs
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:36 aiohappyeyeballs-2.7.1.dist-info
drwxr-xr-x.   4 niroshen niroshen   16384 Aug 25 14:36 aiohttp
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:36 aiohttp-3.14.3.dist-info
drwxr-xr-x.   7 niroshen niroshen     113 Aug 25 14:36 aiohttp_swagger
drwxr-xr-x.   2 niroshen niroshen     102 Aug 25 14:36 aiohttp_swagger-1.0.16.dist-info
drwxr-xr-x.   3 niroshen niroshen      60 Aug 25 14:36 aiosignal
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:36 aiosignal-1.4.0.dist-info
drwxr-xr-x.   3 niroshen niroshen      81 Aug 25 14:36 annotated_types
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:36 annotated_types-0.8.0.dist-info
drwxr-xr-x.  20 niroshen niroshen   16384 Aug 25 14:35 ansible
drwxr-xr-x.   3 niroshen niroshen     144 Aug 25 14:36 ansible-11.11.0.dist-info
drwxr-xr-x.  50 niroshen niroshen   16384 Aug 25 14:35 ansible_collections
drwxr-xr-x.   3 niroshen niroshen   16384 Aug 25 14:36 ansible_compat
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:36 ansible_compat-26.8.0.dist-info
drwxr-xr-x.   3 niroshen niroshen     144 Aug 25 14:35 ansible_core-2.18.10.dist-info
drwxr-xr-x.   3 niroshen niroshen     144 Aug 25 14:36 ansible_lint-26.8.0.dist-info
drwxr-xr-x.   3 niroshen niroshen     120 Aug 25 14:36 ansible_pylibssh-1.4.0.dist-info
drwxr-xr-x.   2 niroshen niroshen      39 Aug 25 14:36 ansible_pylibssh.libs
drwxr-xr-x.   7 niroshen niroshen     101 Aug 25 14:35 ansible_test
drwxr-xr-x.   9 niroshen niroshen   16384 Aug 25 14:36 ansiblelint
drwxr-xr-x.   6 niroshen niroshen   16384 Aug 25 14:34 astroid
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:34 astroid-4.0.4.dist-info
drwxr-xr-x.   3 niroshen niroshen     183 Aug 25 14:34 asttokens
drwxr-xr-x.   3 niroshen niroshen     153 Aug 25 14:34 asttokens-3.0.2.dist-info
drwxr-xr-x.   3 niroshen niroshen      60 Aug 25 14:36 async_lru
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:36 async_lru-2.3.0.dist-info
drwxr-xr-x.   3 niroshen niroshen      44 Aug 25 14:36 ats
drwxr-xr-x.   3 niroshen niroshen   16384 Aug 25 14:36 attr
drwxr-xr-x.   3 niroshen niroshen     179 Aug 25 14:36 attrs
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:36 attrs-26.1.0.dist-info
drwxr-xr-x.   3 niroshen niroshen      85 Aug 25 14:37 backcall
drwxr-xr-x.   2 niroshen niroshen      81 Aug 25 14:37 backcall-0.2.0.dist-info
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:34 bcrypt
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:34 bcrypt-5.0.0.dist-info
drwxr-xr-x.   4 niroshen niroshen   16384 Aug 25 14:36 black
drwxr-xr-x.   3 niroshen niroshen     106 Aug 25 14:36 black-26.5.1.dist-info
drwxr-xr-x.   3 niroshen niroshen     102 Aug 25 14:36 blackd
drwxr-xr-x.   4 niroshen niroshen   16384 Aug 25 14:36 blib2to3
drwxr-xr-x.   3 niroshen niroshen      98 Aug 25 14:36 bracex
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:36 bracex-3.0.1.dist-info
drwxr-xr-x.   3 niroshen niroshen     184 Aug 25 14:35 cachetools
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:35 cachetools-7.1.7.dist-info
drwxr-xr-x.   4 niroshen niroshen     125 Aug 25 14:35 certifi
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:35 certifi-2026.7.22.dist-info
drwxr-xr-x.   3 niroshen niroshen   16384 Aug 25 14:34 cffi
drwxr-xr-x.   3 niroshen niroshen     127 Aug 25 14:34 cffi-2.1.1.dist-info
drwxr-xr-x.   5 niroshen niroshen   16384 Aug 25 14:36 chardet
drwxr-xr-x.   2 niroshen niroshen     126 Aug 25 14:36 chardet-4.0.0.dist-info
drwxr-xr-x.   4 niroshen niroshen   16384 Aug 25 14:35 charset_normalizer
drwxr-xr-x.   3 niroshen niroshen     127 Aug 25 14:35 charset_normalizer-3.5.1.dist-info
drwxr-xr-x.   3 niroshen niroshen   16384 Aug 25 14:34 ciscoconfparse
drwxr-xr-x.   2 niroshen niroshen     104 Aug 25 14:34 ciscoconfparse-1.5.46.dist-info
drwxr-xr-x.   3 niroshen niroshen   16384 Aug 25 14:35 click
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:35 click-8.4.2.dist-info
drwxr-xr-x.   4 niroshen niroshen     149 Aug 25 14:34 colorama
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:34 colorama-0.4.6.dist-info
drwxr-xr-x.   5 niroshen niroshen     182 Aug 25 14:34 cryptography
drwxr-xr-x.   4 niroshen niroshen      95 Aug 25 14:34 cryptography-50.0.1.dist-info
drwxr-xr-x.   3 niroshen niroshen      80 Aug 25 14:34 decorator
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:34 decorator-5.3.1.dist-info
drwxr-xr-x.   3 niroshen niroshen     150 Aug 25 14:37 dict2xml
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:37 dict2xml-1.7.8.dist-info
drwxr-xr-x.   4 niroshen niroshen   16384 Aug 25 14:34 dill
drwxr-xr-x.   2 niroshen niroshen     102 Aug 25 14:34 dill-0.4.1.dist-info
drwxr-xr-x.   3 niroshen niroshen   16384 Aug 25 14:35 distlib
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:35 distlib-0.4.3.dist-info
drwxr-xr-x.   3 niroshen niroshen      96 Aug 25 14:36 distro
drwxr-xr-x.   2 niroshen niroshen     126 Aug 25 14:36 distro-1.9.0.dist-info
-rw-r--r--.   1 niroshen niroshen     151 Aug 25 14:34 distutils-precedence.pth
drwxr-xr-x.   6 niroshen niroshen   16384 Aug 25 14:34 dns
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:34 dnspython-2.8.0.dist-info
drwxr-xr-x.   4 niroshen niroshen   16384 Aug 25 14:36 engineio
drwxr-xr-x.   3 niroshen niroshen      89 Aug 25 14:35 et_xmlfile
drwxr-xr-x.   2 niroshen niroshen     147 Aug 25 14:35 et_xmlfile-2.0.0.dist-info
drwxr-xr-x.   3 niroshen niroshen   16384 Aug 25 14:34 executing
drwxr-xr-x.   2 niroshen niroshen     106 Aug 25 14:34 executing-2.2.1.dist-info
drwxr-xr-x.   2 niroshen niroshen     137 Aug 25 14:37 f5_icontrol_rest-1.3.13-py3.11.egg-info
-rwxr-xr-x.   1 niroshen niroshen  678816 Aug 25 14:36 fd7dcdb10166ebd4db98__mypyc.cpython-311-x86_64-linux-gnu.so
drwxr-xr-x.   4 niroshen niroshen   16384 Aug 25 14:35 filelock
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:35 filelock-3.32.4.dist-info
drwxr-xr-x.   8 niroshen niroshen   16384 Aug 25 14:34 flake8
drwxr-xr-x.   2 niroshen niroshen     143 Aug 25 14:34 flake8-7.3.0.dist-info
drwxr-xr-x.   3 niroshen niroshen     154 Aug 25 14:36 frozenlist
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:36 frozenlist-1.8.0.dist-info
drwxr-xr-x.  10 niroshen niroshen     153 Aug 25 14:35 future
drwxr-xr-x.   2 niroshen niroshen     130 Aug 25 14:35 future-1.0.0.dist-info
drwxr-xr-x.  16 niroshen niroshen   16384 Aug 25 14:37 genie
-rw-r--r--.   1 niroshen niroshen     534 Aug 25 14:37 genie-23.10-py3.11-nspkg.pth
drwxr-xr-x.   2 niroshen niroshen     158 Aug 25 14:37 genie-23.10.dist-info
-rw-r--r--.   1 niroshen niroshen    1142 Aug 25 14:37 genie.libs.clean-23.10-py3.9-nspkg.pth
drwxr-xr-x.   2 niroshen niroshen     141 Aug 25 14:37 genie.libs.clean-23.10.dist-info
-rw-r--r--.   1 niroshen niroshen    1142 Aug 25 14:37 genie.libs.conf-23.10-py3.9-nspkg.pth
drwxr-xr-x.   2 niroshen niroshen     117 Aug 25 14:37 genie.libs.conf-23.10.dist-info
-rw-r--r--.   1 niroshen niroshen    1142 Aug 25 14:37 genie.libs.filetransferutils-23.10-py3.9-nspkg.pth
drwxr-xr-x.   2 niroshen niroshen     141 Aug 25 14:37 genie.libs.filetransferutils-23.10.dist-info
-rw-r--r--.   1 niroshen niroshen    1142 Aug 25 14:37 genie.libs.health-23.10-py3.9-nspkg.pth
drwxr-xr-x.   2 niroshen niroshen     141 Aug 25 14:37 genie.libs.health-23.10.dist-info
-rw-r--r--.   1 niroshen niroshen    1142 Aug 25 14:37 genie.libs.ops-23.10-py3.9-nspkg.pth
drwxr-xr-x.   2 niroshen niroshen     117 Aug 25 14:37 genie.libs.ops-23.10.dist-info
-rw-r--r--.   1 niroshen niroshen    1142 Aug 25 14:37 genie.libs.parser-23.10-py3.9-nspkg.pth
drwxr-xr-x.   2 niroshen niroshen     132 Aug 25 14:37 genie.libs.parser-23.10.dist-info
-rw-r--r--.   1 niroshen niroshen    1142 Aug 25 14:37 genie.libs.sdk-23.10-py3.9-nspkg.pth
drwxr-xr-x.   2 niroshen niroshen     141 Aug 25 14:37 genie.libs.sdk-23.10.dist-info
drwxr-xr-x.   7 niroshen niroshen   16384 Aug 25 14:36 git
drwxr-xr-x.   6 niroshen niroshen   16384 Aug 25 14:36 gitdb
drwxr-xr-x.   2 niroshen niroshen     117 Aug 25 14:36 gitdb-4.0.12.dist-info
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:36 gitpython-3.1.60.dist-info
drwxr-xr-x.   4 niroshen niroshen      34 Aug 25 14:37 google
drwxr-xr-x.   8 niroshen niroshen   16384 Aug 25 14:37 grpc
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:37 grpcio-1.83.0.dist-info
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:37 icontrol
drwxr-xr-x.   3 niroshen niroshen   16384 Aug 25 14:35 idna
drwxr-xr-x.   3 niroshen niroshen     106 Aug 25 14:35 idna-3.19.dist-info
drwxr-xr-x.   4 niroshen niroshen   16384 Aug 25 14:34 importlib_metadata
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:34 importlib_metadata-9.0.0.dist-info
drwxr-xr-x.   3 niroshen niroshen     117 Aug 25 14:35 iniconfig
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:35 iniconfig-2.3.0.dist-info
drwxr-xr-x.   6 niroshen niroshen   16384 Aug 25 14:34 invoke
drwxr-xr-x.   3 niroshen niroshen     127 Aug 25 14:34 invoke-3.0.3.dist-info
drwxr-xr-x.   3 niroshen niroshen      80 Aug 25 14:34 ipdb
drwxr-xr-x.   2 niroshen niroshen     178 Aug 25 14:34 ipdb-0.13.13.dist-info
drwxr-xr-x.   2 niroshen niroshen     143 Aug 25 14:37 ipython-7.31.1.dist-info
drwxr-xr-x.   2 niroshen niroshen     105 Aug 25 14:34 ipython_pygments_lexers-1.1.1.dist-info
-rw-r--r--.   1 niroshen niroshen   19656 Aug 25 14:34 ipython_pygments_lexers.py
drwxr-xr-x.   5 niroshen niroshen   16384 Aug 25 14:34 isort
drwxr-xr-x.   3 niroshen niroshen     106 Aug 25 14:34 isort-8.0.1.dist-info
drwxr-xr-x.   7 niroshen niroshen   16384 Aug 25 14:34 jedi
drwxr-xr-x.   2 niroshen niroshen     125 Aug 25 14:34 jedi-0.20.0.dist-info
drwxr-xr-x.   3 niroshen niroshen   16384 Aug 25 14:35 jinja2
drwxr-xr-x.   3 niroshen niroshen     106 Aug 25 14:35 jinja2-3.1.6.dist-info
drwxr-xr-x.   3 niroshen niroshen      19 Aug 25 14:35 jnpr
drwxr-xr-x.   4 niroshen niroshen   16384 Aug 25 14:37 jsonpickle
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:37 jsonpickle-4.1.2.dist-info
drwxr-xr-x.   3 niroshen niroshen     147 Aug 25 14:34 jsonrpclib
drwxr-xr-x.   2 niroshen niroshen     123 Aug 25 14:34 jsonrpclib-0.2.1.dist-info
drwxr-xr-x.   5 niroshen niroshen   16384 Aug 25 14:36 jsonschema
drwxr-xr-x.   3 niroshen niroshen     106 Aug 25 14:36 jsonschema-4.26.0.dist-info
drwxr-xr-x.   5 niroshen niroshen      88 Aug 25 14:36 jsonschema_specifications
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:36 jsonschema_specifications-2025.9.1.dist-info
drwxr-xr-x.   3 niroshen niroshen      44 Aug 25 14:36 junit_xml
drwxr-xr-x.   2 niroshen niroshen     106 Aug 25 14:36 junit_xml-1.9.dist-info
-rw-r--r--.   1 niroshen niroshen     457 Aug 25 14:35 junos_eznc-2.8.2-py3.13-nspkg.pth
drwxr-xr-x.   3 niroshen niroshen     150 Aug 25 14:35 junos_eznc-2.8.2.dist-info
drwxr-xr-x.   4 niroshen niroshen      93 Aug 25 14:35 libfuturize
drwxr-xr-x.   4 niroshen niroshen      72 Aug 25 14:35 libpasteurize
drwxr-xr-x.   3 niroshen niroshen   16384 Aug 25 14:34 loguru
drwxr-xr-x.   2 niroshen niroshen      66 Aug 25 14:34 loguru-0.7.3.dist-info
drwxr-xr-x.   6 niroshen niroshen   16384 Aug 25 14:35 lxml
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:35 lxml-6.1.2.dist-info
drwxr-xr-x.  10 niroshen niroshen   16384 Aug 25 14:34 markdown_it
drwxr-xr-x.   3 niroshen niroshen     106 Aug 25 14:34 markdown_it_py-4.2.0.dist-info
drwxr-xr-x.   3 niroshen niroshen     167 Aug 25 14:35 markupsafe
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:35 markupsafe-3.0.3.dist-info
drwxr-xr-x.   3 niroshen niroshen     102 Aug 25 14:34 matplotlib_inline
drwxr-xr-x.   3 niroshen niroshen     106 Aug 25 14:34 matplotlib_inline-0.2.2.dist-info
drwxr-xr-x.   2 niroshen niroshen     126 Aug 25 14:34 mccabe-0.7.0.dist-info
-rw-r--r--.   1 niroshen niroshen   10654 Aug 25 14:34 mccabe.py
drwxr-xr-x.   3 niroshen niroshen     146 Aug 25 14:34 mdurl
drwxr-xr-x.   2 niroshen niroshen      81 Aug 25 14:34 mdurl-0.1.2.dist-info
drwxr-xr-x.   3 niroshen niroshen     167 Aug 25 14:36 multidict
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:36 multidict-6.7.1.dist-info
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:35 mypy_extensions-1.1.0.dist-info
-rw-r--r--.   1 niroshen niroshen    7754 Aug 25 14:35 mypy_extensions.py
drwxr-xr-x.   5 niroshen niroshen   16384 Aug 25 14:34 nacl
drwxr-xr-x.  13 niroshen niroshen   16384 Aug 25 14:36 napalm
drwxr-xr-x.   2 niroshen niroshen      90 Aug 25 14:36 napalm-5.2.0.dist-info
drwxr-xr-x.   6 niroshen niroshen   16384 Aug 25 14:35 ncclient
drwxr-xr-x.   2 niroshen niroshen     137 Aug 25 14:35 ncclient-0.7.0-py3.11.egg-info
drwxr-xr-x.   8 niroshen niroshen     174 Aug 25 14:35 netaddr
drwxr-xr-x.   2 niroshen niroshen     149 Aug 25 14:35 netaddr-1.3.0.dist-info
drwxr-xr-x. 104 niroshen niroshen   16384 Aug 25 14:36 netmiko
drwxr-xr-x.   2 niroshen niroshen     105 Aug 25 14:36 netmiko-4.7.0.dist-info
drwxr-xr-x.   6 niroshen niroshen   16384 Aug 25 14:36 netutils
drwxr-xr-x.   2 niroshen niroshen      81 Aug 25 14:36 netutils-1.18.0.dist-info
drwxr-xr-x.   5 niroshen niroshen     109 Aug 25 14:36 nornir
drwxr-xr-x.   3 niroshen niroshen     123 Aug 25 14:36 nornir-3.6.0.dist-info
drwxr-xr-x.   4 niroshen niroshen      59 Aug 25 14:36 nornir_ansible
drwxr-xr-x.   2 niroshen niroshen     143 Aug 25 14:36 nornir_ansible-2023.12.28.dist-info
drwxr-xr-x.   4 niroshen niroshen      59 Aug 25 14:36 nornir_jinja2
drwxr-xr-x.   3 niroshen niroshen      99 Aug 25 14:36 nornir_jinja2-1.0.0.dist-info
drwxr-xr-x.   4 niroshen niroshen      75 Aug 25 14:36 nornir_napalm
drwxr-xr-x.   3 niroshen niroshen     123 Aug 25 14:36 nornir_napalm-0.6.0.dist-info
drwxr-xr-x.   4 niroshen niroshen      59 Aug 25 14:36 nornir_netbox
drwxr-xr-x.   2 niroshen niroshen     122 Aug 25 14:36 nornir_netbox-0.3.0.dist-info
drwxr-xr-x.   5 niroshen niroshen      76 Aug 25 14:36 nornir_netmiko
drwxr-xr-x.   2 niroshen niroshen     122 Aug 25 14:36 nornir_netmiko-1.0.1.dist-info
drwxr-xr-x.   4 niroshen niroshen      59 Aug 25 14:36 nornir_utils
drwxr-xr-x.   3 niroshen niroshen     123 Aug 25 14:36 nornir_utils-0.3.0.dist-info
drwxr-xr-x.   4 niroshen niroshen      77 Aug 25 14:34 ntc_templates
drwxr-xr-x.   2 niroshen niroshen      98 Aug 25 14:34 ntc_templates-9.2.0.dist-info
drwxr-xr-x.   3 niroshen niroshen     119 Aug 25 14:35 nxapi_plumbing
drwxr-xr-x.   2 niroshen niroshen     137 Aug 25 14:35 nxapi_plumbing-0.5.2-py3.11.egg-info
drwxr-xr-x.  21 niroshen niroshen   16384 Aug 25 14:35 openpyxl
drwxr-xr-x.   2 niroshen niroshen     123 Aug 25 14:35 openpyxl-3.1.5.dist-info
drwxr-xr-x.   4 niroshen niroshen   16384 Aug 25 14:35 packaging
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:35 packaging-26.3.dist-info
drwxr-xr-x.   3 niroshen niroshen   16384 Aug 25 14:34 paramiko
drwxr-xr-x.   3 niroshen niroshen     120 Aug 25 14:34 paramiko-4.0.0.dist-info
drwxr-xr-x.   5 niroshen niroshen   16384 Aug 25 14:34 parso
drwxr-xr-x.   2 niroshen niroshen     125 Aug 25 14:34 parso-0.8.7.dist-info
drwxr-xr-x.   9 niroshen niroshen   16384 Aug 25 14:34 passlib
drwxr-xr-x.   2 niroshen niroshen     118 Aug 25 14:34 passlib-1.7.4.dist-info
drwxr-xr-x.   7 niroshen niroshen     105 Aug 25 14:35 past
drwxr-xr-x.   5 niroshen niroshen   16384 Aug 25 14:35 pathspec
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:35 pathspec-1.1.1.dist-info
drwxr-xr-x.   4 niroshen niroshen   16384 Aug 25 14:34 pdbr
drwxr-xr-x.   3 niroshen niroshen     123 Aug 25 14:34 pdbr-0.9.8.dist-info
drwxr-xr-x.   2 niroshen niroshen   16384 Aug 25 14:34 pep8-1.7.1.dist-info
-rw-r--r--.   1 niroshen niroshen   82878 Aug 25 14:34 pep8.py
drwxr-xr-x.   3 niroshen niroshen   16384 Aug 25 14:34 pexpect
drwxr-xr-x.   2 niroshen niroshen     119 Aug 25 14:34 pexpect-4.9.0.dist-info
drwxr-xr-x.   2 niroshen niroshen     131 Aug 25 14:37 pickleshare-0.7.5.dist-info
-rw-r--r--.   1 niroshen niroshen    9942 Aug 25 14:37 pickleshare.py
drwxr-xr-x.   5 niroshen niroshen     136 Aug 25 14:37 pip
drwxr-xr-x.   3 niroshen niroshen     123 Aug 25 14:37 pip-26.2.1.dist-info
drwxr-xr-x.   5 niroshen niroshen      73 Aug 25 14:34 pkg_resources
drwxr-xr-x.   3 niroshen niroshen   16384 Aug 25 14:34 platformdirs
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:34 platformdirs-4.11.4.dist-info
drwxr-xr-x.   3 niroshen niroshen     191 Aug 25 14:35 pluggy
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:35 pluggy-1.6.0.dist-info
drwxr-xr-x.   3 niroshen niroshen     120 Aug 25 14:37 ply
drwxr-xr-x.   2 niroshen niroshen     131 Aug 25 14:37 ply-3.11.dist-info
drwxr-xr-x.   3 niroshen niroshen     141 Aug 25 14:36 prettytable
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:36 prettytable-3.18.0.dist-info
drwxr-xr-x.  18 niroshen niroshen   16384 Aug 25 14:34 prompt_toolkit
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:34 prompt_toolkit-3.0.53.dist-info
drwxr-xr-x.   3 niroshen niroshen     187 Aug 25 14:36 propcache
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:36 propcache-0.5.2.dist-info
drwxr-xr-x.   2 niroshen niroshen      81 Aug 25 14:37 protobuf-7.36.0.dist-info
drwxr-xr-x.   3 niroshen niroshen   16384 Aug 25 14:34 psutil
drwxr-xr-x.   2 niroshen niroshen     102 Aug 25 14:34 psutil-7.2.2.dist-info
drwxr-xr-x.   3 niroshen niroshen     100 Aug 25 14:34 ptyprocess
drwxr-xr-x.   2 niroshen niroshen      81 Aug 25 14:34 ptyprocess-0.7.0.dist-info
drwxr-xr-x.   3 niroshen niroshen     137 Aug 25 14:34 pure_eval
drwxr-xr-x.   2 niroshen niroshen     106 Aug 25 14:34 pure_eval-0.2.3.dist-info
-rw-r--r--.   1 niroshen niroshen     329 Aug 25 14:35 py.py
drwxr-xr-x.   6 niroshen niroshen     115 Aug 25 14:34 pyasn1
drwxr-xr-x.   2 niroshen niroshen     139 Aug 25 14:34 pyasn1-0.4.8.dist-info
drwxr-xr-x.  20 niroshen niroshen   16384 Aug 25 14:36 pyats
-rw-r--r--.   1 niroshen niroshen     534 Aug 25 14:36 pyats-23.10-py3.11-nspkg.pth
drwxr-xr-x.   2 niroshen niroshen     158 Aug 25 14:36 pyats-23.10.dist-info
-rw-r--r--.   1 niroshen niroshen     534 Aug 25 14:36 pyats.aereport-23.10-py3.11-nspkg.pth
drwxr-xr-x.   2 niroshen niroshen     117 Aug 25 14:36 pyats.aereport-23.10.dist-info
-rw-r--r--.   1 niroshen niroshen     534 Aug 25 14:36 pyats.aetest-23.10-py3.11-nspkg.pth
drwxr-xr-x.   2 niroshen niroshen     117 Aug 25 14:36 pyats.aetest-23.10.dist-info
-rw-r--r--.   1 niroshen niroshen     534 Aug 25 14:36 pyats.async-23.10-py3.11-nspkg.pth
drwxr-xr-x.   2 niroshen niroshen     117 Aug 25 14:36 pyats.async-23.10.dist-info
-rw-r--r--.   1 niroshen niroshen     534 Aug 25 14:36 pyats.connections-23.10-py3.11-nspkg.pth
drwxr-xr-x.   2 niroshen niroshen     117 Aug 25 14:36 pyats.connections-23.10.dist-info
-rw-r--r--.   1 niroshen niroshen     534 Aug 25 14:36 pyats.datastructures-23.10-py3.11-nspkg.pth
drwxr-xr-x.   2 niroshen niroshen     117 Aug 25 14:36 pyats.datastructures-23.10.dist-info
-rw-r--r--.   1 niroshen niroshen     534 Aug 25 14:36 pyats.easypy-23.10-py3.11-nspkg.pth
drwxr-xr-x.   2 niroshen niroshen     141 Aug 25 14:36 pyats.easypy-23.10.dist-info
-rw-r--r--.   1 niroshen niroshen     534 Aug 25 14:36 pyats.kleenex-23.10-py3.11-nspkg.pth
drwxr-xr-x.   2 niroshen niroshen     141 Aug 25 14:36 pyats.kleenex-23.10.dist-info
-rw-r--r--.   1 niroshen niroshen     534 Aug 25 14:36 pyats.log-23.10-py3.11-nspkg.pth
drwxr-xr-x.   2 niroshen niroshen     141 Aug 25 14:36 pyats.log-23.10.dist-info
-rw-r--r--.   1 niroshen niroshen     534 Aug 25 14:36 pyats.reporter-23.10-py3.11-nspkg.pth
drwxr-xr-x.   2 niroshen niroshen     141 Aug 25 14:36 pyats.reporter-23.10.dist-info
-rw-r--r--.   1 niroshen niroshen     534 Aug 25 14:36 pyats.results-23.10-py3.11-nspkg.pth
drwxr-xr-x.   2 niroshen niroshen     117 Aug 25 14:36 pyats.results-23.10.dist-info
-rw-r--r--.   1 niroshen niroshen     534 Aug 25 14:36 pyats.tcl-23.10-py3.11-nspkg.pth
drwxr-xr-x.   2 niroshen niroshen     117 Aug 25 14:36 pyats.tcl-23.10.dist-info
-rw-r--r--.   1 niroshen niroshen     534 Aug 25 14:36 pyats.topology-23.10-py3.11-nspkg.pth
drwxr-xr-x.   2 niroshen niroshen     141 Aug 25 14:36 pyats.topology-23.10.dist-info
-rw-r--r--.   1 niroshen niroshen     534 Aug 25 14:36 pyats.utils-23.10-py3.11-nspkg.pth
drwxr-xr-x.   2 niroshen niroshen     141 Aug 25 14:36 pyats.utils-23.10.dist-info
drwxr-xr-x.   2 niroshen niroshen     126 Aug 25 14:34 pycodestyle-2.14.0.dist-info
-rw-r--r--.   1 niroshen niroshen  101885 Aug 25 14:34 pycodestyle.py
drwxr-xr-x.   3 niroshen niroshen     181 Aug 25 14:34 pycparser
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:34 pycparser-3.0.dist-info
drwxr-xr-x.   8 niroshen niroshen   16384 Aug 25 14:36 pydantic
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:36 pydantic-2.13.4.dist-info
drwxr-xr-x.   3 niroshen niroshen     162 Aug 25 14:36 pydantic_core
drwxr-xr-x.   4 niroshen niroshen      95 Aug 25 14:36 pydantic_core-2.46.4.dist-info
drwxr-xr-x.   4 niroshen niroshen   16384 Aug 25 14:34 pydocstyle
drwxr-xr-x.   2 niroshen niroshen      90 Aug 25 14:34 pydocstyle-6.3.0.dist-info
drwxr-xr-x.   4 niroshen niroshen     106 Aug 25 14:35 pyeapi
drwxr-xr-x.   2 niroshen niroshen     137 Aug 25 14:35 pyeapi-1.0.4-py3.11.egg-info
drwxr-xr-x.   5 niroshen niroshen     160 Aug 25 14:34 pyflakes
drwxr-xr-x.   2 niroshen niroshen     126 Aug 25 14:34 pyflakes-3.4.0.dist-info
drwxr-xr-x.   4 niroshen niroshen   16384 Aug 25 14:37 pyftpdlib
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:37 pyftpdlib-2.2.0.dist-info
drwxr-xr-x.   7 niroshen niroshen   16384 Aug 25 14:34 pygal
drwxr-xr-x.   2 niroshen niroshen     134 Aug 25 14:34 pygal-3.1.3.dist-info
drwxr-xr-x.   7 niroshen niroshen   16384 Aug 25 14:34 pygments
drwxr-xr-x.   3 niroshen niroshen     106 Aug 25 14:34 pygments-2.21.0.dist-info
drwxr-xr-x.   5 niroshen niroshen   16384 Aug 25 14:34 pylama
drwxr-xr-x.   2 niroshen niroshen     143 Aug 25 14:34 pylama-8.4.1.dist-info
drwxr-xr-x.   4 niroshen niroshen   16384 Aug 25 14:36 pylibsshext
drwxr-xr-x.  12 niroshen niroshen   16384 Aug 25 14:34 pylint
drwxr-xr-x.   3 niroshen niroshen     144 Aug 25 14:34 pylint-4.0.7.dist-info
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:34 pynacl-1.6.2.dist-info
drwxr-xr-x.   6 niroshen niroshen      88 Aug 25 14:35 pynetbox
drwxr-xr-x.   3 niroshen niroshen     120 Aug 25 14:35 pynetbox-7.8.0.dist-info
drwxr-xr-x.   6 niroshen niroshen   16384 Aug 25 14:35 pyparsing
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:35 pyparsing-3.3.2.dist-info
drwxr-xr-x.   3 niroshen niroshen   16384 Aug 25 14:35 pyproject_api
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:35 pyproject_api-1.11.0.dist-info
drwxr-xr-x.   2 niroshen niroshen     155 Aug 25 14:35 pyserial-3.5.dist-info
drwxr-xr-x.  11 niroshen niroshen   16384 Aug 25 14:37 pysmi
drwxr-xr-x.   2 niroshen niroshen     109 Aug 25 14:37 pysmi_lextudio-1.4.3.dist-info
drwxr-xr-x.   8 niroshen niroshen     192 Aug 25 14:37 pysnmp
drwxr-xr-x.   3 niroshen niroshen      99 Aug 25 14:34 pysnmp-7.1.29.dist-info
drwxr-xr-x.   2 niroshen niroshen      85 Aug 25 14:37 pysnmp_lextudio-5.0.29.dist-info
drwxr-xr-x.   3 niroshen niroshen      87 Aug 25 14:37 pysnmpcrypto
drwxr-xr-x.   2 niroshen niroshen     122 Aug 25 14:37 pysnmpcrypto-0.0.4.dist-info
drwxr-xr-x.   3 niroshen niroshen      79 Aug 25 14:35 pytest
drwxr-xr-x.   3 niroshen niroshen     144 Aug 25 14:35 pytest-9.1.1.dist-info
drwxr-xr-x.   4 niroshen niroshen   16384 Aug 25 14:35 python_discovery
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:35 python_discovery-1.5.3.dist-info
drwxr-xr-x.   2 niroshen niroshen     102 Aug 25 14:36 python_engineio-3.14.2.dist-info
drwxr-xr-x.   2 niroshen niroshen     102 Aug 25 14:36 python_socketio-4.6.1.dist-info
drwxr-xr-x.   3 niroshen niroshen   16384 Aug 25 14:36 pytokens
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:36 pytokens-0.4.1.dist-info
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:35 pyyaml-6.0.3.dist-info
drwxr-xr-x.   4 niroshen niroshen   16384 Aug 25 14:36 referencing
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:36 referencing-0.37.0.dist-info
drwxr-xr-x.   3 niroshen niroshen   16384 Aug 25 14:35 requests
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:35 requests-2.34.2.dist-info
drwxr-xr-x.   4 niroshen niroshen   16384 Aug 25 14:35 resolvelib
drwxr-xr-x.   2 niroshen niroshen     102 Aug 25 14:35 resolvelib-1.0.1.dist-info
drwxr-xr-x.   3 niroshen niroshen      23 Aug 25 14:37 rest
-rw-r--r--.   1 niroshen niroshen     529 Aug 25 14:37 rest.connector-23.10-py3.9-nspkg.pth
drwxr-xr-x.   2 niroshen niroshen     117 Aug 25 14:37 rest.connector-23.10.dist-info
drwxr-xr-x.   4 niroshen niroshen   16384 Aug 25 14:34 rich
drwxr-xr-x.   3 niroshen niroshen      99 Aug 25 14:34 rich-15.0.0.dist-info
drwxr-xr-x.   3 niroshen niroshen     124 Aug 25 14:36 rpds
drwxr-xr-x.   4 niroshen niroshen      95 Aug 25 14:36 rpds_py-2026.6.3.dist-info
drwxr-xr-x.   3 niroshen niroshen      18 Aug 25 14:36 ruamel
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:36 ruamel_yaml-0.19.1.dist-info
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:36 ruamel_yaml_clib-0.2.15.dist-info
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:35 scp-0.16.1.dist-info
-rw-r--r--.   1 niroshen niroshen   22716 Aug 25 14:35 scp.py
drwxr-xr-x.   6 niroshen niroshen   16384 Aug 25 14:35 serial
drwxr-xr-x.   8 niroshen niroshen   16384 Aug 25 14:34 setuptools
drwxr-xr-x.   2 niroshen niroshen     143 Aug 25 14:34 setuptools-65.5.1.dist-info
drwxr-xr-x.   2 niroshen niroshen     102 Aug 25 14:35 six-1.17.0.dist-info
-rw-r--r--.   1 niroshen niroshen   34703 Aug 25 14:35 six.py
drwxr-xr-x.   4 niroshen niroshen     100 Aug 25 14:36 smmap
drwxr-xr-x.   3 niroshen niroshen     119 Aug 25 14:36 smmap-5.0.3.dist-info
drwxr-xr-x.   3 niroshen niroshen   16384 Aug 25 14:34 snowballstemmer
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:34 snowballstemmer-3.1.1.dist-info
drwxr-xr-x.   3 niroshen niroshen   16384 Aug 25 14:36 socketio
drwxr-xr-x.   3 niroshen niroshen     152 Aug 25 14:34 stack_data
drwxr-xr-x.   2 niroshen niroshen     106 Aug 25 14:34 stack_data-0.6.3.dist-info
drwxr-xr-x.   3 niroshen niroshen      60 Aug 25 14:36 subprocess_tee
drwxr-xr-x.   2 niroshen niroshen     102 Aug 25 14:36 subprocess_tee-0.4.2.dist-info
drwxr-xr-x.   2 niroshen niroshen   16384 Aug 25 14:34 testdata
drwxr-xr-x.   3 niroshen niroshen     119 Aug 25 14:34 textfsm
drwxr-xr-x.   3 niroshen niroshen     127 Aug 25 14:34 textfsm-2.1.0.dist-info
drwxr-xr-x.   3 niroshen niroshen   16384 Aug 25 14:37 tftpy
drwxr-xr-x.   2 niroshen niroshen     117 Aug 25 14:37 tftpy-0.8.0-py3.11.egg-info
drwxr-xr-x.   3 niroshen niroshen      78 Aug 25 14:35 tomli_w
drwxr-xr-x.   2 niroshen niroshen      81 Aug 25 14:35 tomli_w-1.2.0.dist-info
drwxr-xr-x.   3 niroshen niroshen   16384 Aug 25 14:34 tomlkit
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:34 tomlkit-0.15.1.dist-info
drwxr-xr-x.  10 niroshen niroshen   16384 Aug 25 14:35 tox
drwxr-xr-x.   3 niroshen niroshen     123 Aug 25 14:35 tox-4.60.1.dist-info
drwxr-xr-x.   4 niroshen niroshen   16384 Aug 25 14:37 tqdm
drwxr-xr-x.   3 niroshen niroshen     127 Aug 25 14:37 tqdm-4.70.0.dist-info
drwxr-xr-x.   6 niroshen niroshen     153 Aug 25 14:34 traitlets
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:34 traitlets-5.16.1.dist-info
drwxr-xr-x.   5 niroshen niroshen     186 Aug 25 14:35 transitions
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:35 transitions-0.9.3.dist-info
drwxr-xr-x.  13 niroshen niroshen   16384 Aug 25 14:36 ttp
drwxr-xr-x.   3 niroshen niroshen     106 Aug 25 14:36 ttp-0.10.1.dist-info
drwxr-xr-x.   8 niroshen niroshen     151 Aug 25 14:36 ttp_templates
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:36 ttp_templates-0.5.11.dist-info
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:34 typing_extensions-4.16.0.dist-info
-rw-r--r--.   1 niroshen niroshen  165012 Aug 25 14:34 typing_extensions.py
drwxr-xr-x.   3 niroshen niroshen     135 Aug 25 14:36 typing_inspection
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:36 typing_inspection-0.4.4.dist-info
drwxr-xr-x.  16 niroshen niroshen   16384 Aug 25 14:36 unicon
drwxr-xr-x.   2 niroshen niroshen     111 Aug 25 14:36 unicon-23.10.dist-info
drwxr-xr-x.   2 niroshen niroshen     102 Aug 25 14:36 unicon.plugins-23.10.dist-info
drwxr-xr-x.   6 niroshen niroshen   16384 Aug 25 14:35 urllib3
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:35 urllib3-2.7.0.dist-info
drwxr-xr-x.  11 niroshen niroshen   16384 Aug 25 14:35 virtualenv
drwxr-xr-x.   3 niroshen niroshen     106 Aug 25 14:35 virtualenv-21.7.5.dist-info
drwxr-xr-x.   3 niroshen niroshen   16384 Aug 25 14:36 wcmatch
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:36 wcmatch-11.0.1.dist-info
drwxr-xr-x.   4 niroshen niroshen   16384 Aug 25 14:34 wcwidth
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:34 wcwidth-0.8.2.dist-info
drwxr-xr-x.   4 niroshen niroshen   16384 Aug 25 14:37 wheel
drwxr-xr-x.   3 niroshen niroshen     106 Aug 25 14:37 wheel-0.48.0.dist-info
drwxr-xr-x.   3 niroshen niroshen     120 Aug 25 14:34 xmltodict-1.0.4.dist-info
-rw-r--r--.   1 niroshen niroshen   23693 Aug 25 14:34 xmltodict.py
drwxr-xr-x.   3 niroshen niroshen   16384 Aug 25 14:35 yaml
drwxr-xr-x.   5 niroshen niroshen     171 Aug 25 14:36 yamllint
drwxr-xr-x.   3 niroshen niroshen     127 Aug 25 14:36 yamllint-1.38.0.dist-info
drwxr-xr-x.   4 niroshen niroshen     101 Aug 25 14:35 yamlloader
drwxr-xr-x.   3 niroshen niroshen      82 Aug 25 14:35 yamlloader-1.6.0.dist-info
drwxr-xr-x.   3 niroshen niroshen      23 Aug 25 14:37 yang
-rw-r--r--.   1 niroshen niroshen     529 Aug 25 14:37 yang.connector-23.10-py3.9-nspkg.pth
drwxr-xr-x.   2 niroshen niroshen     117 Aug 25 14:37 yang.connector-23.10.dist-info
drwxr-xr-x.   3 niroshen niroshen   16384 Aug 25 14:36 yarl
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:36 yarl-1.24.5.dist-info
drwxr-xr-x.   4 niroshen niroshen      94 Aug 25 14:34 zipp
drwxr-xr-x.   3 niroshen niroshen     103 Aug 25 14:34 zipp-4.1.0.dist-info
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ ls -al ~/VENV/py3_venv/lib/python3.11/site-packages/ntc_templates
total 120
drwxr-xr-x.   4 niroshen niroshen    77 Aug 25 14:34 .
drwxr-xr-x. 372 niroshen niroshen 16384 Aug 25 14:37 ..
-rw-r--r--.   1 niroshen niroshen   260 Aug 25 14:34 __init__.py
drwxr-xr-x.   2 niroshen niroshen    67 Aug 25 14:34 __pycache__
-rw-r--r--.   1 niroshen niroshen  3006 Aug 25 14:34 parse.py
drwxr-xr-x.   2 niroshen niroshen 65536 Aug 25 14:34 templates
(py3_venv) [niroshen@norn19a netmiko_textfsm]$
(py3_venv) [niroshen@norn19a netmiko_textfsm]$
(py3_venv) [niroshen@norn19a netmiko_textfsm]$
(py3_venv) [niroshen@norn19a netmiko_textfsm]$ cd ..
(py3_venv) [niroshen@norn19a class3]$ ls
inventory_filtering   my_terminal_logs  netmiko_textfsm  resolution_and_preference_extras
inventory_preference  napalm_getters    nornir_pdb
(py3_venv) [niroshen@norn19a class3]$ ls my_terminal_logs/
02_inventory_resolution.log  03_inventory_filtering.log  04_resolution_and_preference_extras.log  05_nornir_pdb.log
(py3_venv) [niroshen@norn19a class3]$
(py3_venv) [niroshen@norn19a class3]$
(py3_venv) [niroshen@norn19a class3]$ vi 0607_netmiko_textfsm.log

