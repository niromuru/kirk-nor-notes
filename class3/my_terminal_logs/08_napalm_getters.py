
(py3_venv) [niroshen@norn19a class3]$
(py3_venv) [niroshen@norn19a class3]$
(py3_venv) [niroshen@norn19a class3]$ ls
inventory_filtering   my_terminal_logs  netmiko_textfsm  resolution_and_preference_extras
inventory_preference  napalm_getters    nornir_pdb
(py3_venv) [niroshen@norn19a class3]$
(py3_venv) [niroshen@norn19a class3]$ cd napalm_getters/
(py3_venv) [niroshen@norn19a napalm_getters]$ ls
config.yaml  getters.py  getters.txt
(py3_venv) [niroshen@norn19a napalm_getters]$
(py3_venv) [niroshen@norn19a napalm_getters]$
(py3_venv) [niroshen@norn19a napalm_getters]$ cat config.yaml
inventory:
  plugin: SimpleInventory
  options:
    host_file: "~/nornir_inventory/hosts.yaml"
    group_file: "~/nornir_inventory/groups.yaml"
    defaults_file: "~/nornir_inventory/defaults.yaml"

logging:
  log_file: nornir.out

runner:
  plugin: serial
(py3_venv) [niroshen@norn19a napalm_getters]$
(py3_venv) [niroshen@norn19a napalm_getters]$
(py3_venv) [niroshen@norn19a napalm_getters]$ cat getters.py
import pdbr  # noqa
from rich import print
from nornir import InitNornir
from nornir_napalm.plugins.tasks import napalm_get
from nornir_utils.plugins.functions import print_result


def main():
    nr = InitNornir(config_file="config.yaml")

    # pdbr.set_trace()

    nr = nr.filter(name="srx2")
    print(nr.inventory.hosts)

    results = nr.run(task=napalm_get, getters=["config"])
    print_result(results)

    results = nr.run(task=napalm_get, getters=["config"], retrieve="running")
    print_result(results)

    results = nr.run(task=napalm_get, getters=["config", "facts"], retrieve="running")
    print_result(results)

    print(nr.data.failed_hosts)
    nr.data.recover_host("srx2")

    results = nr.run(
        task=napalm_get,
        getters=["config", "facts"],
        getters_options={"config": {"retrieve": "running"}},
    )
    print_result(results)


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a napalm_getters]$
(py3_venv) [niroshen@norn19a napalm_getters]$
(py3_venv) [niroshen@norn19a napalm_getters]$ vi getters.py
(py3_venv) [niroshen@norn19a napalm_getters]$
(py3_venv) [niroshen@norn19a napalm_getters]$
(py3_venv) [niroshen@norn19a napalm_getters]$ cat getters.py
import pdbr  # noqa
from rich import print
from nornir import InitNornir
from nornir_napalm.plugins.tasks import napalm_get
from nornir_utils.plugins.functions import print_result


def main():
    nr = InitNornir(config_file="config.yaml")

    pdbr.set_trace()

    nr = nr.filter(name="srx2")
    print(nr.inventory.hosts)

    results = nr.run(task=napalm_get, getters=["config"])
    print_result(results)

    results = nr.run(task=napalm_get, getters=["config"], retrieve="running")
    print_result(results)

    results = nr.run(task=napalm_get, getters=["config", "facts"], retrieve="running")
    print_result(results)

    print(nr.data.failed_hosts)
    nr.data.recover_host("srx2")

    results = nr.run(
        task=napalm_get,
        getters=["config", "facts"],
        getters_options={"config": {"retrieve": "running"}},
    )
    print_result(results)


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a napalm_getters]$
(py3_venv) [niroshen@norn19a napalm_getters]$ python getters.py
> /home/niroshen/kirk-nor-notes/class3/napalm_getters/getters.py(13)main()
     11     pdbr.set_trace()
     12
---> 13     nr = nr.filter(name="srx2")
     14     print(nr.inventory.hosts)
     15

(Pdbr) nr.inventory.hosts
{
    'cisco3': Host: cisco3,
    'cisco4': Host: cisco4,
    'nxos1': Host: nxos1,
    'nxos2': Host: nxos2,
    'arista1': Host: arista1,
    'arista2': Host: arista2,
    'arista3': Host: arista3,
    'arista4': Host: arista4,
    'srx2': Host: srx2
}
(Pdbr) h

Documented commands (type help <topic>):
========================================
EOF        cont      help        log       q                source     up
a          context   i           longlist  quit             sql        v
alias      continue  ia          n         r                src        varstree
args       d         ignore      next      restart          step       vt
b          debug     inspect     p         return           syn        w
break      diff      inspectall  pdef      retval           syntax     whatis
bt         disable   interact    pdoc      run              tbreak     where
c          display   j           pfile     rv               u          whereami
cl         down      jump        pinfo     s                unalias
clear      enable    l           pinfo2    search           undisplay
commands   exit      list        pp        skip_hidden      unt
condition  h         ll          psource   skip_predicates  until

Miscellaneous help topics:
==========================
exec  pdb

╭───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
│ Visit https://github.com/cansarigol/pdbr for more!                                                                                │
╰───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
(Pdbr) help n
n(ext)
        Continue execution until the next line in the current function
        is reached or it returns.
(Pdbr) n
> /home/niroshen/kirk-nor-notes/class3/napalm_getters/getters.py(14)main()
     12
     13     nr = nr.filter(name="srx2")
---> 14     print(nr.inventory.hosts)
     15
     16     results = nr.run(task=napalm_get, getters=["config"])

(Pdbr) nr.inventory.hosts
{'srx2': Host: srx2}
(Pdbr) list
      9     nr = InitNornir(config_file="config.yaml")
     10
     11     pdbr.set_trace()
     12
     13     nr = nr.filter(name="srx2")
---> 14     print(nr.inventory.hosts)
     15
     16     results = nr.run(task=napalm_get, getters=["config"])
     17     print_result(results)
     18
     19     results = nr.run(task=napalm_get, getters=["config"], retrieve="running")

(Pdbr) n
{'srx2': Host: srx2}
> /home/niroshen/kirk-nor-notes/class3/napalm_getters/getters.py(16)main()
     14     print(nr.inventory.hosts)
     15
---> 16     results = nr.run(task=napalm_get, getters=["config"])
     17     print_result(results)
     18

(Pdbr) n
> /home/niroshen/kirk-nor-notes/class3/napalm_getters/getters.py(17)main()
     15
     16     results = nr.run(task=napalm_get, getters=["config"])
---> 17     print_result(results)
     18
     19     results = nr.run(task=napalm_get, getters=["config"], retrieve="running")

(Pdbr) n
napalm_get**********************************************************************
* srx2 ** changed : False ******************************************************
vvvv napalm_get ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
{ 'config': { 'candidate': '\n'
                           '## Last changed: 2026-09-21 04:15:48 PDT\n'
                           'version 12.1X46-D35.1;\n'
                           '# Reset configuration back to pynet standard '
                           'config\n'
                           'system {\n'
                           '    host-name srx2;\n'
                           '    time-zone America/Los_Angeles;\n'
                           '    location building "San Francisco";\n'
                           '    root-authentication {\n'
                           '        encrypted-password '
                           '"$1$UDEQns1Q$EiZM1alOx.1DO3WNOz8iW.";\n'
                           '    }\n'
                           '    name-server {\n'
                           '        1.1.1.1;\n'
                           '        8.8.8.8;\n'
                           '    }\n'
                           '    login {\n'
                           '        user admin {\n'
                           '            uid 2001;\n'
                           '            class super-user;\n'
                           '            authentication {\n'
                           '                encrypted-password '
                           '"$1$yoajmPix$8zbI8teGohrepw1Z/kdOF/";\n'
                           '            }\n'
                           '        }\n'
                           '        user pyclass {\n'
                           '            uid 2000;\n'
                           '            class super-user;\n'
                           '            authentication {\n'
                           '                encrypted-password '
                           '"$1$/0rnYesX$FIwu133NvE1/puR3lySF11";\n'
                           '            }\n'
                           '        }\n'
                           '        password {\n'
                           '            minimum-changes 0;\n'
                           '        }\n'
                           '    }\n'
                           '    services {\n'
                           '        ssh {\n'
                           '            protocol-version v2;\n'
                           '        }\n'
                           '        netconf {\n'
                           '            ssh;\n'
                           '        }\n'
                           '    }\n'
                           '    syslog {\n'
                           '        archive size 120k files 3;\n'
                           '        user * {\n'
                           '            any emergency;\n'
                           '        }\n'
                           '        file messages {\n'
                           '            any critical;\n'
                           '            authorization info;\n'
                           '        }\n'
                           '        file interactive-commands {\n'
                           '            interactive-commands error;\n'
                           '        }\n'
                           '        log-rotate-frequency 5;\n'
                           '    }\n'
                           '    max-configurations-on-flash 5;\n'
                           '    max-configuration-rollbacks 5;\n'
                           '    license {\n'
                           '        autoupdate {\n'
                           '            url '
                           'https://ae1.juniper.net/junos/key_retrieval;\n'
                           '        }\n'
                           '    }\n'
                           '    ntp {\n'
                           '        server 130.126.24.24;\n'
                           '        server 152.2.21.1;\n'
                           '    }\n'
                           '}\n'
                           'interfaces {\n'
                           '    fe-0/0/0 {\n'
                           '        unit 0;\n'
                           '    }\n'
                           '    fe-0/0/1 {\n'
                           '        unit 0 {\n'
                           '            family ethernet-switching {\n'
                           '                vlan {\n'
                           '                    members vlan-trust;\n'
                           '                }\n'
                           '            }\n'
                           '        }\n'
                           '    }\n'
                           '    fe-0/0/2 {\n'
                           '        unit 0 {\n'
                           '            family ethernet-switching {\n'
                           '                vlan {\n'
                           '                    members vlan-trust;\n'
                           '                }\n'
                           '            }\n'
                           '        }\n'
                           '    }\n'
                           '    fe-0/0/3 {\n'
                           '        unit 0 {\n'
                           '            family ethernet-switching {\n'
                           '                vlan {\n'
                           '                    members vlan-trust;\n'
                           '                }\n'
                           '            }\n'
                           '        }\n'
                           '    }\n'
                           '    fe-0/0/4 {\n'
                           '        unit 0 {\n'
                           '            family ethernet-switching {\n'
                           '                vlan {\n'
                           '                    members vlan-trust;\n'
                           '                }\n'
                           '            }\n'
                           '        }\n'
                           '    }\n'
                           '    fe-0/0/5 {\n'
                           '        unit 0 {\n'
                           '            family ethernet-switching {\n'
                           '                vlan {\n'
                           '                    members vlan-trust;\n'
                           '                }\n'
                           '            }\n'
                           '        }\n'
                           '    }\n'
                           '    fe-0/0/6 {\n'
                           '        unit 0 {\n'
                           '            family ethernet-switching {\n'
                           '                vlan {\n'
                           '                    members vlan-trust;\n'
                           '                }\n'
                           '            }\n'
                           '        }\n'
                           '    }\n'
                           '    fe-0/0/7 {\n'
                           '        unit 0 {\n'
                           '            family ethernet-switching {\n'
                           '                vlan {\n'
                           '                    members vlan-trust;\n'
                           '                }\n'
                           '            }\n'
                           '        }\n'
                           '    }\n'
                           '    pt-1/0/0 {\n'
                           '        unit 0;\n'
                           '    }\n'
                           '    vlan {\n'
                           '        unit 0 {\n'
                           '            description "Management Vlan 0";\n'
                           '            family inet {\n'
                           '                address 10.220.88.42/24;\n'
                           '            }\n'
                           '        }\n'
                           '    }\n'
                           '}\n'
                           'routing-options {\n'
                           '    static {\n'
                           '        route 0.0.0.0/0 next-hop 10.220.88.1;\n'
                           '    }\n'
                           '}\n'
                           'protocols {\n'
                           '    lldp {\n'
                           '        interface all;\n'
                           '    }\n'
                           '    stp;\n'
                           '}\n'
                           'security {\n'
                           '    screen {\n'
                           '        ids-option untrust-screen {\n'
                           '            icmp {\n'
                           '                ping-death;\n'
                           '            }\n'
                           '            ip {\n'
                           '                source-route-option;\n'
                           '                tear-drop;\n'
                           '            }\n'
                           '            tcp {\n'
                           '                syn-flood {\n'
                           '                    alarm-threshold 1024;\n'
                           '                    attack-threshold 200;\n'
                           '                    source-threshold 1024;\n'
                           '                    destination-threshold 2048;\n'
                           '                    timeout 20;\n'
                           '                }\n'
                           '                land;\n'
                           '            }\n'
                           '        }\n'
                           '    }\n'
                           '    nat {\n'
                           '        source {\n'
                           '            rule-set trust-to-untrust {\n'
                           '                from zone trust;\n'
                           '                to zone untrust;\n'
                           '                rule source-nat-rule {\n'
                           '                    match {\n'
                           '                        source-address 0.0.0.0/0;\n'
                           '                    }\n'
                           '                    then {\n'
                           '                        source-nat {\n'
                           '                            interface;\n'
                           '                        }\n'
                           '                    }\n'
                           '                }\n'
                           '            }\n'
                           '        }\n'
                           '    }\n'
                           '    policies {\n'
                           '        from-zone trust to-zone untrust {\n'
                           '            policy trust-to-untrust {\n'
                           '                match {\n'
                           '                    source-address any;\n'
                           '                    destination-address any;\n'
                           '                    application any;\n'
                           '                }\n'
                           '                then {\n'
                           '                    permit;\n'
                           '                }\n'
                           '            }\n'
                           '        }\n'
                           '    }\n'
                           '    zones {\n'
                           '        security-zone trust {\n'
                           '            host-inbound-traffic {\n'
                           '                system-services {\n'
                           '                    all;\n'
                           '                }\n'
                           '                protocols {\n'
                           '                    all;\n'
                           '                }\n'
                           '            }\n'
                           '            interfaces {\n'
                           '                vlan.0;\n'
                           '            }\n'
                           '        }\n'
                           '        security-zone untrust {\n'
                           '            screen untrust-screen;\n'
                           '            interfaces {\n'
                           '                fe-0/0/0.0 {\n'
                           '                    host-inbound-traffic {\n'
                           '                        system-services {\n'
                           '                            dhcp;\n'
                           '                            tftp;\n'
                           '                        }\n'
                           '                    }\n'
                           '                }\n'
                           '                pt-1/0/0.0 {\n'
                           '                    host-inbound-traffic {\n'
                           '                        system-services {\n'
                           '                            dhcp;\n'
                           '                            tftp;\n'
                           '                        }\n'
                           '                    }\n'
                           '                }\n'
                           '            }\n'
                           '        }\n'
                           '    }\n'
                           '}\n'
                           'firewall {\n'
                           '    family inet {\n'
                           '        filter EXTERNAL-IN-V4 {\n'
                           '            term BLOCK-SPOOFED {\n'
                           '                from {\n'
                           '                    source-address {\n'
                           '                        17.255.254.0/23;\n'
                           '                        17.255.252.0/22;\n'
                           '                    }\n'
                           '                }\n'
                           '                then {\n'
                           '                    discard;\n'
                           '                }\n'
                           '            }\n'
                           '        }\n'
                           '    }\n'
                           '}\n'
                           'vlans {\n'
                           '    vlan-trust {\n'
                           '        vlan-id 3;\n'
                           '        l3-interface vlan.0;\n'
                           '    }\n'
                           '}\n',
              'running': '\n'
                         '## Last commit: 2026-09-17 11:53:11 PDT by pyclass\n'
                         'version 12.1X46-D35.1;\n'
                         '# Reset configuration back to pynet standard config\n'
                         'system {\n'
                         '    host-name srx2;\n'
                         '    time-zone America/Los_Angeles;\n'
                         '    location building "San Francisco";\n'
                         '    root-authentication {\n'
                         '        encrypted-password '
                         '"$1$UDEQns1Q$EiZM1alOx.1DO3WNOz8iW.";\n'
                         '    }\n'
                         '    name-server {\n'
                         '        1.1.1.1;\n'
                         '        8.8.8.8;\n'
                         '    }\n'
                         '    login {\n'
                         '        user admin {\n'
                         '            uid 2001;\n'
                         '            class super-user;\n'
                         '            authentication {\n'
                         '                encrypted-password '
                         '"$1$yoajmPix$8zbI8teGohrepw1Z/kdOF/";\n'
                         '            }\n'
                         '        }\n'
                         '        user pyclass {\n'
                         '            uid 2000;\n'
                         '            class super-user;\n'
                         '            authentication {\n'
                         '                encrypted-password '
                         '"$1$/0rnYesX$FIwu133NvE1/puR3lySF11";\n'
                         '            }\n'
                         '        }\n'
                         '        password {\n'
                         '            minimum-changes 0;\n'
                         '        }\n'
                         '    }\n'
                         '    services {\n'
                         '        ssh {\n'
                         '            protocol-version v2;\n'
                         '        }\n'
                         '        netconf {\n'
                         '            ssh;\n'
                         '        }\n'
                         '    }\n'
                         '    syslog {\n'
                         '        archive size 120k files 3;\n'
                         '        user * {\n'
                         '            any emergency;\n'
                         '        }\n'
                         '        file messages {\n'
                         '            any critical;\n'
                         '            authorization info;\n'
                         '        }\n'
                         '        file interactive-commands {\n'
                         '            interactive-commands error;\n'
                         '        }\n'
                         '        log-rotate-frequency 5;\n'
                         '    }\n'
                         '    max-configurations-on-flash 5;\n'
                         '    max-configuration-rollbacks 5;\n'
                         '    license {\n'
                         '        autoupdate {\n'
                         '            url '
                         'https://ae1.juniper.net/junos/key_retrieval;\n'
                         '        }\n'
                         '    }\n'
                         '    ntp {\n'
                         '        server 130.126.24.24;\n'
                         '        server 152.2.21.1;\n'
                         '    }\n'
                         '}\n'
                         'interfaces {\n'
                         '    fe-0/0/0 {\n'
                         '        unit 0;\n'
                         '    }\n'
                         '    fe-0/0/1 {\n'
                         '        unit 0 {\n'
                         '            family ethernet-switching {\n'
                         '                vlan {\n'
                         '                    members vlan-trust;\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    fe-0/0/2 {\n'
                         '        unit 0 {\n'
                         '            family ethernet-switching {\n'
                         '                vlan {\n'
                         '                    members vlan-trust;\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    fe-0/0/3 {\n'
                         '        unit 0 {\n'
                         '            family ethernet-switching {\n'
                         '                vlan {\n'
                         '                    members vlan-trust;\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    fe-0/0/4 {\n'
                         '        unit 0 {\n'
                         '            family ethernet-switching {\n'
                         '                vlan {\n'
                         '                    members vlan-trust;\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    fe-0/0/5 {\n'
                         '        unit 0 {\n'
                         '            family ethernet-switching {\n'
                         '                vlan {\n'
                         '                    members vlan-trust;\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    fe-0/0/6 {\n'
                         '        unit 0 {\n'
                         '            family ethernet-switching {\n'
                         '                vlan {\n'
                         '                    members vlan-trust;\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    fe-0/0/7 {\n'
                         '        unit 0 {\n'
                         '            family ethernet-switching {\n'
                         '                vlan {\n'
                         '                    members vlan-trust;\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    pt-1/0/0 {\n'
                         '        unit 0;\n'
                         '    }\n'
                         '    vlan {\n'
                         '        unit 0 {\n'
                         '            description "Management Vlan 0";\n'
                         '            family inet {\n'
                         '                address 10.220.88.42/24;\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '}\n'
                         'routing-options {\n'
                         '    static {\n'
                         '        route 0.0.0.0/0 next-hop 10.220.88.1;\n'
                         '    }\n'
                         '}\n'
                         'protocols {\n'
                         '    lldp {\n'
                         '        interface all;\n'
                         '    }\n'
                         '    stp;\n'
                         '}\n'
                         'security {\n'
                         '    screen {\n'
                         '        ids-option untrust-screen {\n'
                         '            icmp {\n'
                         '                ping-death;\n'
                         '            }\n'
                         '            ip {\n'
                         '                source-route-option;\n'
                         '                tear-drop;\n'
                         '            }\n'
                         '            tcp {\n'
                         '                syn-flood {\n'
                         '                    alarm-threshold 1024;\n'
                         '                    attack-threshold 200;\n'
                         '                    source-threshold 1024;\n'
                         '                    destination-threshold 2048;\n'
                         '                    timeout 20;\n'
                         '                }\n'
                         '                land;\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    nat {\n'
                         '        source {\n'
                         '            rule-set trust-to-untrust {\n'
                         '                from zone trust;\n'
                         '                to zone untrust;\n'
                         '                rule source-nat-rule {\n'
                         '                    match {\n'
                         '                        source-address 0.0.0.0/0;\n'
                         '                    }\n'
                         '                    then {\n'
                         '                        source-nat {\n'
                         '                            interface;\n'
                         '                        }\n'
                         '                    }\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    policies {\n'
                         '        from-zone trust to-zone untrust {\n'
                         '            policy trust-to-untrust {\n'
                         '                match {\n'
                         '                    source-address any;\n'
                         '                    destination-address any;\n'
                         '                    application any;\n'
                         '                }\n'
                         '                then {\n'
                         '                    permit;\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    zones {\n'
                         '        security-zone trust {\n'
                         '            host-inbound-traffic {\n'
                         '                system-services {\n'
                         '                    all;\n'
                         '                }\n'
                         '                protocols {\n'
                         '                    all;\n'
                         '                }\n'
                         '            }\n'
                         '            interfaces {\n'
                         '                vlan.0;\n'
                         '            }\n'
                         '        }\n'
                         '        security-zone untrust {\n'
                         '            screen untrust-screen;\n'
                         '            interfaces {\n'
                         '                fe-0/0/0.0 {\n'
                         '                    host-inbound-traffic {\n'
                         '                        system-services {\n'
                         '                            dhcp;\n'
                         '                            tftp;\n'
                         '                        }\n'
                         '                    }\n'
                         '                }\n'
                         '                pt-1/0/0.0 {\n'
                         '                    host-inbound-traffic {\n'
                         '                        system-services {\n'
                         '                            dhcp;\n'
                         '                            tftp;\n'
                         '                        }\n'
                         '                    }\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '}\n'
                         'firewall {\n'
                         '    family inet {\n'
                         '        filter EXTERNAL-IN-V4 {\n'
                         '            term BLOCK-SPOOFED {\n'
                         '                from {\n'
                         '                    source-address {\n'
                         '                        17.255.254.0/23;\n'
                         '                        17.255.252.0/22;\n'
                         '                    }\n'
                         '                }\n'
                         '                then {\n'
                         '                    discard;\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '}\n'
                         'vlans {\n'
                         '    vlan-trust {\n'
                         '        vlan-id 3;\n'
                         '        l3-interface vlan.0;\n'
                         '    }\n'
                         '}\n',
              'startup': ''}}
^^^^ END napalm_get ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
> /home/niroshen/kirk-nor-notes/class3/napalm_getters/getters.py(19)main()
     17     print_result(results)
     18
---> 19     results = nr.run(task=napalm_get, getters=["config"], retrieve="running")
     20     print_result(results)
     21

(Pdbr) list
     14     print(nr.inventory.hosts)
     15
     16     results = nr.run(task=napalm_get, getters=["config"])
     17     print_result(results)
     18
---> 19     results = nr.run(task=napalm_get, getters=["config"], retrieve="running")
     20     print_result(results)
     21
     22     results = nr.run(task=napalm_get, getters=["config", "facts"], retrieve="running")
     23     print_result(results)
     24

(Pdbr)
     25     print(nr.data.failed_hosts)
     26     nr.data.recover_host("srx2")
     27
     28     results = nr.run(
     29         task=napalm_get,
     30         getters=["config", "facts"],
     31         getters_options={"config": {"retrieve": "running"}},
     32     )
     33     print_result(results)
     34
     35

(Pdbr) n
> /home/niroshen/kirk-nor-notes/class3/napalm_getters/getters.py(20)main()
     18
     19     results = nr.run(task=napalm_get, getters=["config"], retrieve="running")
---> 20     print_result(results)
     21
     22     results = nr.run(task=napalm_get, getters=["config", "facts"], retrieve="running")

(Pdbr) n
napalm_get**********************************************************************
* srx2 ** changed : False ******************************************************
vvvv napalm_get ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
{ 'config': { 'candidate': '',
              'running': '\n'
                         '## Last commit: 2026-09-17 11:53:11 PDT by pyclass\n'
                         'version 12.1X46-D35.1;\n'
                         '# Reset configuration back to pynet standard config\n'
                         'system {\n'
                         '    host-name srx2;\n'
                         '    time-zone America/Los_Angeles;\n'
                         '    location building "San Francisco";\n'
                         '    root-authentication {\n'
                         '        encrypted-password '
                         '"$1$UDEQns1Q$EiZM1alOx.1DO3WNOz8iW.";\n'
                         '    }\n'
                         '    name-server {\n'
                         '        1.1.1.1;\n'
                         '        8.8.8.8;\n'
                         '    }\n'
                         '    login {\n'
                         '        user admin {\n'
                         '            uid 2001;\n'
                         '            class super-user;\n'
                         '            authentication {\n'
                         '                encrypted-password '
                         '"$1$yoajmPix$8zbI8teGohrepw1Z/kdOF/";\n'
                         '            }\n'
                         '        }\n'
                         '        user pyclass {\n'
                         '            uid 2000;\n'
                         '            class super-user;\n'
                         '            authentication {\n'
                         '                encrypted-password '
                         '"$1$/0rnYesX$FIwu133NvE1/puR3lySF11";\n'
                         '            }\n'
                         '        }\n'
                         '        password {\n'
                         '            minimum-changes 0;\n'
                         '        }\n'
                         '    }\n'
                         '    services {\n'
                         '        ssh {\n'
                         '            protocol-version v2;\n'
                         '        }\n'
                         '        netconf {\n'
                         '            ssh;\n'
                         '        }\n'
                         '    }\n'
                         '    syslog {\n'
                         '        archive size 120k files 3;\n'
                         '        user * {\n'
                         '            any emergency;\n'
                         '        }\n'
                         '        file messages {\n'
                         '            any critical;\n'
                         '            authorization info;\n'
                         '        }\n'
                         '        file interactive-commands {\n'
                         '            interactive-commands error;\n'
                         '        }\n'
                         '        log-rotate-frequency 5;\n'
                         '    }\n'
                         '    max-configurations-on-flash 5;\n'
                         '    max-configuration-rollbacks 5;\n'
                         '    license {\n'
                         '        autoupdate {\n'
                         '            url '
                         'https://ae1.juniper.net/junos/key_retrieval;\n'
                         '        }\n'
                         '    }\n'
                         '    ntp {\n'
                         '        server 130.126.24.24;\n'
                         '        server 152.2.21.1;\n'
                         '    }\n'
                         '}\n'
                         'interfaces {\n'
                         '    fe-0/0/0 {\n'
                         '        unit 0;\n'
                         '    }\n'
                         '    fe-0/0/1 {\n'
                         '        unit 0 {\n'
                         '            family ethernet-switching {\n'
                         '                vlan {\n'
                         '                    members vlan-trust;\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    fe-0/0/2 {\n'
                         '        unit 0 {\n'
                         '            family ethernet-switching {\n'
                         '                vlan {\n'
                         '                    members vlan-trust;\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    fe-0/0/3 {\n'
                         '        unit 0 {\n'
                         '            family ethernet-switching {\n'
                         '                vlan {\n'
                         '                    members vlan-trust;\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    fe-0/0/4 {\n'
                         '        unit 0 {\n'
                         '            family ethernet-switching {\n'
                         '                vlan {\n'
                         '                    members vlan-trust;\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    fe-0/0/5 {\n'
                         '        unit 0 {\n'
                         '            family ethernet-switching {\n'
                         '                vlan {\n'
                         '                    members vlan-trust;\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    fe-0/0/6 {\n'
                         '        unit 0 {\n'
                         '            family ethernet-switching {\n'
                         '                vlan {\n'
                         '                    members vlan-trust;\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    fe-0/0/7 {\n'
                         '        unit 0 {\n'
                         '            family ethernet-switching {\n'
                         '                vlan {\n'
                         '                    members vlan-trust;\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    pt-1/0/0 {\n'
                         '        unit 0;\n'
                         '    }\n'
                         '    vlan {\n'
                         '        unit 0 {\n'
                         '            description "Management Vlan 0";\n'
                         '            family inet {\n'
                         '                address 10.220.88.42/24;\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '}\n'
                         'routing-options {\n'
                         '    static {\n'
                         '        route 0.0.0.0/0 next-hop 10.220.88.1;\n'
                         '    }\n'
                         '}\n'
                         'protocols {\n'
                         '    lldp {\n'
                         '        interface all;\n'
                         '    }\n'
                         '    stp;\n'
                         '}\n'
                         'security {\n'
                         '    screen {\n'
                         '        ids-option untrust-screen {\n'
                         '            icmp {\n'
                         '                ping-death;\n'
                         '            }\n'
                         '            ip {\n'
                         '                source-route-option;\n'
                         '                tear-drop;\n'
                         '            }\n'
                         '            tcp {\n'
                         '                syn-flood {\n'
                         '                    alarm-threshold 1024;\n'
                         '                    attack-threshold 200;\n'
                         '                    source-threshold 1024;\n'
                         '                    destination-threshold 2048;\n'
                         '                    timeout 20;\n'
                         '                }\n'
                         '                land;\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    nat {\n'
                         '        source {\n'
                         '            rule-set trust-to-untrust {\n'
                         '                from zone trust;\n'
                         '                to zone untrust;\n'
                         '                rule source-nat-rule {\n'
                         '                    match {\n'
                         '                        source-address 0.0.0.0/0;\n'
                         '                    }\n'
                         '                    then {\n'
                         '                        source-nat {\n'
                         '                            interface;\n'
                         '                        }\n'
                         '                    }\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    policies {\n'
                         '        from-zone trust to-zone untrust {\n'
                         '            policy trust-to-untrust {\n'
                         '                match {\n'
                         '                    source-address any;\n'
                         '                    destination-address any;\n'
                         '                    application any;\n'
                         '                }\n'
                         '                then {\n'
                         '                    permit;\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    zones {\n'
                         '        security-zone trust {\n'
                         '            host-inbound-traffic {\n'
                         '                system-services {\n'
                         '                    all;\n'
                         '                }\n'
                         '                protocols {\n'
                         '                    all;\n'
                         '                }\n'
                         '            }\n'
                         '            interfaces {\n'
                         '                vlan.0;\n'
                         '            }\n'
                         '        }\n'
                         '        security-zone untrust {\n'
                         '            screen untrust-screen;\n'
                         '            interfaces {\n'
                         '                fe-0/0/0.0 {\n'
                         '                    host-inbound-traffic {\n'
                         '                        system-services {\n'
                         '                            dhcp;\n'
                         '                            tftp;\n'
                         '                        }\n'
                         '                    }\n'
                         '                }\n'
                         '                pt-1/0/0.0 {\n'
                         '                    host-inbound-traffic {\n'
                         '                        system-services {\n'
                         '                            dhcp;\n'
                         '                            tftp;\n'
                         '                        }\n'
                         '                    }\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '}\n'
                         'firewall {\n'
                         '    family inet {\n'
                         '        filter EXTERNAL-IN-V4 {\n'
                         '            term BLOCK-SPOOFED {\n'
                         '                from {\n'
                         '                    source-address {\n'
                         '                        17.255.254.0/23;\n'
                         '                        17.255.252.0/22;\n'
                         '                    }\n'
                         '                }\n'
                         '                then {\n'
                         '                    discard;\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '}\n'
                         'vlans {\n'
                         '    vlan-trust {\n'
                         '        vlan-id 3;\n'
                         '        l3-interface vlan.0;\n'
                         '    }\n'
                         '}\n',
              'startup': ''}}
^^^^ END napalm_get ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
> /home/niroshen/kirk-nor-notes/class3/napalm_getters/getters.py(22)main()
     20     print_result(results)
     21
---> 22     results = nr.run(task=napalm_get, getters=["config", "facts"], retrieve="running")
     23     print_result(results)
     24

(Pdbr) n
> /home/niroshen/kirk-nor-notes/class3/napalm_getters/getters.py(23)main()
     21
     22     results = nr.run(task=napalm_get, getters=["config", "facts"], retrieve="running")
---> 23     print_result(results)
     24
     25     print(nr.data.failed_hosts)

(Pdbr) n
napalm_get**********************************************************************
* srx2 ** changed : False ******************************************************
vvvv napalm_get ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv ERROR
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py", line 102, in start
    r = self.task(self, **self.params)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir_napalm/plugins/tasks/napalm_get.py", line 41, in napalm_get
    result[g] = method(**options)
                ^^^^^^^^^^^^^^^^^
TypeError: JunOSDriver.get_facts() got an unexpected keyword argument 'retrieve'

^^^^ END napalm_get ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
> /home/niroshen/kirk-nor-notes/class3/napalm_getters/getters.py(25)main()
     23     print_result(results)
     24
---> 25     print(nr.data.failed_hosts)
     26     nr.data.recover_host("srx2")
     27

(Pdbr) n
{'srx2'}
> /home/niroshen/kirk-nor-notes/class3/napalm_getters/getters.py(26)main()
     24
     25     print(nr.data.failed_hosts)
---> 26     nr.data.recover_host("srx2")
     27
     28     results = nr.run(

(Pdbr) n
> /home/niroshen/kirk-nor-notes/class3/napalm_getters/getters.py(28)main()
     26     nr.data.recover_host("srx2")
     27
---> 28     results = nr.run(
     29         task=napalm_get,
     30         getters=["config", "facts"],

(Pdbr) print(nr.data.failed_hosts)
set()
(Pdbr) n
> /home/niroshen/kirk-nor-notes/class3/napalm_getters/getters.py(29)main()
     27
     28     results = nr.run(
---> 29         task=napalm_get,
     30         getters=["config", "facts"],
     31         getters_options={"config": {"retrieve": "running"}},

(Pdbr) n
> /home/niroshen/kirk-nor-notes/class3/napalm_getters/getters.py(30)main()
     28     results = nr.run(
     29         task=napalm_get,
---> 30         getters=["config", "facts"],
     31         getters_options={"config": {"retrieve": "running"}},
     32     )

(Pdbr) n
> /home/niroshen/kirk-nor-notes/class3/napalm_getters/getters.py(31)main()
     29         task=napalm_get,
     30         getters=["config", "facts"],
---> 31         getters_options={"config": {"retrieve": "running"}},
     32     )
     33     print_result(results)

(Pdbr) n
> /home/niroshen/kirk-nor-notes/class3/napalm_getters/getters.py(28)main()
     26     nr.data.recover_host("srx2")
     27
---> 28     results = nr.run(
     29         task=napalm_get,
     30         getters=["config", "facts"],

(Pdbr) list
     23     print_result(results)
     24
     25     print(nr.data.failed_hosts)
     26     nr.data.recover_host("srx2")
     27
---> 28     results = nr.run(
     29         task=napalm_get,
     30         getters=["config", "facts"],
     31         getters_options={"config": {"retrieve": "running"}},
     32     )
     33     print_result(results)

(Pdbr) n
> /home/niroshen/kirk-nor-notes/class3/napalm_getters/getters.py(33)main()
     31         getters_options={"config": {"retrieve": "running"}},
     32     )
---> 33     print_result(results)
     34
     35

(Pdbr) n
napalm_get**********************************************************************
* srx2 ** changed : False ******************************************************
vvvv napalm_get ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
{ 'config': { 'candidate': '',
              'running': '\n'
                         '## Last commit: 2026-09-17 11:53:11 PDT by pyclass\n'
                         'version 12.1X46-D35.1;\n'
                         '# Reset configuration back to pynet standard config\n'
                         'system {\n'
                         '    host-name srx2;\n'
                         '    time-zone America/Los_Angeles;\n'
                         '    location building "San Francisco";\n'
                         '    root-authentication {\n'
                         '        encrypted-password '
                         '"$1$UDEQns1Q$EiZM1alOx.1DO3WNOz8iW.";\n'
                         '    }\n'
                         '    name-server {\n'
                         '        1.1.1.1;\n'
                         '        8.8.8.8;\n'
                         '    }\n'
                         '    login {\n'
                         '        user admin {\n'
                         '            uid 2001;\n'
                         '            class super-user;\n'
                         '            authentication {\n'
                         '                encrypted-password '
                         '"$1$yoajmPix$8zbI8teGohrepw1Z/kdOF/";\n'
                         '            }\n'
                         '        }\n'
                         '        user pyclass {\n'
                         '            uid 2000;\n'
                         '            class super-user;\n'
                         '            authentication {\n'
                         '                encrypted-password '
                         '"$1$/0rnYesX$FIwu133NvE1/puR3lySF11";\n'
                         '            }\n'
                         '        }\n'
                         '        password {\n'
                         '            minimum-changes 0;\n'
                         '        }\n'
                         '    }\n'
                         '    services {\n'
                         '        ssh {\n'
                         '            protocol-version v2;\n'
                         '        }\n'
                         '        netconf {\n'
                         '            ssh;\n'
                         '        }\n'
                         '    }\n'
                         '    syslog {\n'
                         '        archive size 120k files 3;\n'
                         '        user * {\n'
                         '            any emergency;\n'
                         '        }\n'
                         '        file messages {\n'
                         '            any critical;\n'
                         '            authorization info;\n'
                         '        }\n'
                         '        file interactive-commands {\n'
                         '            interactive-commands error;\n'
                         '        }\n'
                         '        log-rotate-frequency 5;\n'
                         '    }\n'
                         '    max-configurations-on-flash 5;\n'
                         '    max-configuration-rollbacks 5;\n'
                         '    license {\n'
                         '        autoupdate {\n'
                         '            url '
                         'https://ae1.juniper.net/junos/key_retrieval;\n'
                         '        }\n'
                         '    }\n'
                         '    ntp {\n'
                         '        server 130.126.24.24;\n'
                         '        server 152.2.21.1;\n'
                         '    }\n'
                         '}\n'
                         'interfaces {\n'
                         '    fe-0/0/0 {\n'
                         '        unit 0;\n'
                         '    }\n'
                         '    fe-0/0/1 {\n'
                         '        unit 0 {\n'
                         '            family ethernet-switching {\n'
                         '                vlan {\n'
                         '                    members vlan-trust;\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    fe-0/0/2 {\n'
                         '        unit 0 {\n'
                         '            family ethernet-switching {\n'
                         '                vlan {\n'
                         '                    members vlan-trust;\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    fe-0/0/3 {\n'
                         '        unit 0 {\n'
                         '            family ethernet-switching {\n'
                         '                vlan {\n'
                         '                    members vlan-trust;\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    fe-0/0/4 {\n'
                         '        unit 0 {\n'
                         '            family ethernet-switching {\n'
                         '                vlan {\n'
                         '                    members vlan-trust;\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    fe-0/0/5 {\n'
                         '        unit 0 {\n'
                         '            family ethernet-switching {\n'
                         '                vlan {\n'
                         '                    members vlan-trust;\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    fe-0/0/6 {\n'
                         '        unit 0 {\n'
                         '            family ethernet-switching {\n'
                         '                vlan {\n'
                         '                    members vlan-trust;\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    fe-0/0/7 {\n'
                         '        unit 0 {\n'
                         '            family ethernet-switching {\n'
                         '                vlan {\n'
                         '                    members vlan-trust;\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    pt-1/0/0 {\n'
                         '        unit 0;\n'
                         '    }\n'
                         '    vlan {\n'
                         '        unit 0 {\n'
                         '            description "Management Vlan 0";\n'
                         '            family inet {\n'
                         '                address 10.220.88.42/24;\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '}\n'
                         'routing-options {\n'
                         '    static {\n'
                         '        route 0.0.0.0/0 next-hop 10.220.88.1;\n'
                         '    }\n'
                         '}\n'
                         'protocols {\n'
                         '    lldp {\n'
                         '        interface all;\n'
                         '    }\n'
                         '    stp;\n'
                         '}\n'
                         'security {\n'
                         '    screen {\n'
                         '        ids-option untrust-screen {\n'
                         '            icmp {\n'
                         '                ping-death;\n'
                         '            }\n'
                         '            ip {\n'
                         '                source-route-option;\n'
                         '                tear-drop;\n'
                         '            }\n'
                         '            tcp {\n'
                         '                syn-flood {\n'
                         '                    alarm-threshold 1024;\n'
                         '                    attack-threshold 200;\n'
                         '                    source-threshold 1024;\n'
                         '                    destination-threshold 2048;\n'
                         '                    timeout 20;\n'
                         '                }\n'
                         '                land;\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    nat {\n'
                         '        source {\n'
                         '            rule-set trust-to-untrust {\n'
                         '                from zone trust;\n'
                         '                to zone untrust;\n'
                         '                rule source-nat-rule {\n'
                         '                    match {\n'
                         '                        source-address 0.0.0.0/0;\n'
                         '                    }\n'
                         '                    then {\n'
                         '                        source-nat {\n'
                         '                            interface;\n'
                         '                        }\n'
                         '                    }\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    policies {\n'
                         '        from-zone trust to-zone untrust {\n'
                         '            policy trust-to-untrust {\n'
                         '                match {\n'
                         '                    source-address any;\n'
                         '                    destination-address any;\n'
                         '                    application any;\n'
                         '                }\n'
                         '                then {\n'
                         '                    permit;\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '    zones {\n'
                         '        security-zone trust {\n'
                         '            host-inbound-traffic {\n'
                         '                system-services {\n'
                         '                    all;\n'
                         '                }\n'
                         '                protocols {\n'
                         '                    all;\n'
                         '                }\n'
                         '            }\n'
                         '            interfaces {\n'
                         '                vlan.0;\n'
                         '            }\n'
                         '        }\n'
                         '        security-zone untrust {\n'
                         '            screen untrust-screen;\n'
                         '            interfaces {\n'
                         '                fe-0/0/0.0 {\n'
                         '                    host-inbound-traffic {\n'
                         '                        system-services {\n'
                         '                            dhcp;\n'
                         '                            tftp;\n'
                         '                        }\n'
                         '                    }\n'
                         '                }\n'
                         '                pt-1/0/0.0 {\n'
                         '                    host-inbound-traffic {\n'
                         '                        system-services {\n'
                         '                            dhcp;\n'
                         '                            tftp;\n'
                         '                        }\n'
                         '                    }\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '}\n'
                         'firewall {\n'
                         '    family inet {\n'
                         '        filter EXTERNAL-IN-V4 {\n'
                         '            term BLOCK-SPOOFED {\n'
                         '                from {\n'
                         '                    source-address {\n'
                         '                        17.255.254.0/23;\n'
                         '                        17.255.252.0/22;\n'
                         '                    }\n'
                         '                }\n'
                         '                then {\n'
                         '                    discard;\n'
                         '                }\n'
                         '            }\n'
                         '        }\n'
                         '    }\n'
                         '}\n'
                         'vlans {\n'
                         '    vlan-trust {\n'
                         '        vlan-id 3;\n'
                         '        l3-interface vlan.0;\n'
                         '    }\n'
                         '}\n',
              'startup': ''},
  'facts': { 'fqdn': 'srx2',
             'hostname': 'srx2',
             'interface_list': [ 'fe-0/0/0',
                                 'gr-0/0/0',
                                 'ip-0/0/0',
                                 'lsq-0/0/0',
                                 'lt-0/0/0',
                                 'mt-0/0/0',
                                 'sp-0/0/0',
                                 'fe-0/0/1',
                                 'fe-0/0/2',
                                 'fe-0/0/3',
                                 'fe-0/0/4',
                                 'fe-0/0/5',
                                 'fe-0/0/6',
                                 'fe-0/0/7',
                                 'pt-1/0/0',
                                 'gre',
                                 'ipip',
                                 'irb',
                                 'lo0',
                                 'lsi',
                                 'mtun',
                                 'pimd',
                                 'pime',
                                 'pp0',
                                 'ppd0',
                                 'ppe0',
                                 'st0',
                                 'tap',
                                 'vlan'],
             'model': 'SRX110H2-VA',
             'os_version': '12.1X46-D35.1',
             'serial_number': 'CA2418AF0190',
             'uptime': 80862929.0,
             'vendor': 'Juniper'}}
^^^^ END napalm_get ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
None
> /home/niroshen/kirk-nor-notes/class3/napalm_getters/getters.py(33)main()
     31         getters_options={"config": {"retrieve": "running"}},
     32     )
---> 33     print_result(results)
     34
     35

(Pdbr)
None
> /home/niroshen/kirk-nor-notes/class3/napalm_getters/getters.py(37)<module>()
     33     print_result(results)
     34
     35
     36 if __name__ == "__main__":
---> 37     main()

(Pdbr) n
--Call--
> /home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/colorama/ansitowin32.py(28)__getattr__()
     26         self.__convertor = converter
     27
---> 28     def __getattr__(self, name):
     29         return getattr(self.__wrapped, name)
     30

(Pdbr) n
> /home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/colorama/ansitowin32.py(29)__getattr__()
     27
     28     def __getattr__(self, name):
---> 29         return getattr(self.__wrapped, name)
     30
     31     def __enter__(self, *args, **kwargs):

(Pdbr) n
<built-in met...x7f9d913a4040>
> /home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/colorama/ansitowin32.py(29)__getattr__()
     27
     28     def __getattr__(self, name):
---> 29         return getattr(self.__wrapped, name)
     30
     31     def __enter__(self, *args, **kwargs):

(Pdbr) n
--Call--
> /home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/colorama/ansitowin32.py(28)__getattr__()
     26         self.__convertor = converter
     27
---> 28     def __getattr__(self, name):
     29         return getattr(self.__wrapped, name)
     30

(Pdbr) n
> /home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/colorama/ansitowin32.py(29)__getattr__()
     27
     28     def __getattr__(self, name):
---> 29         return getattr(self.__wrapped, name)
     30
     31     def __enter__(self, *args, **kwargs):

(Pdbr) n
<built-in met...x7f9d912cbed0>
> /home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/colorama/ansitowin32.py(29)__getattr__()
     27
     28     def __getattr__(self, name):
---> 29         return getattr(self.__wrapped, name)
     30
     31     def __enter__(self, *args, **kwargs):

(Pdbr) n
--Call--
> /usr/lib64/python3.11/threading.py(1541)_shutdown()
   1539 _main_thread = _MainThread()
   1540
-> 1541 def _shutdown():
   1542     """
   1543     Wait until the Python thread state of all non-daemon threads get deleted.

(Pdbr) n
> /usr/lib64/python3.11/threading.py(1550)_shutdown()
   1548     # is nearly dead.  So we release it here.  Note that just calling _stop()
   1549     # isn't enough:  other threads may already be waiting on _tstate_lock.
-> 1550     if _main_thread._is_stopped:
   1551         # _shutdown() was already called
   1552         return

(Pdbr) n
> /usr/lib64/python3.11/threading.py(1555)_shutdown()
   1553
   1554     global _SHUTTING_DOWN
-> 1555     _SHUTTING_DOWN = True
   1556     # Main thread
   1557     tlock = _main_thread._tstate_lock

(Pdbr) n
> /usr/lib64/python3.11/threading.py(1557)_shutdown()
   1555     _SHUTTING_DOWN = True
   1556     # Main thread
-> 1557     tlock = _main_thread._tstate_lock
   1558     # The main thread isn't finished yet, so its thread state lock can't have
   1559     # been released.

(Pdbr) n
> /usr/lib64/python3.11/threading.py(1560)_shutdown()
   1558     # The main thread isn't finished yet, so its thread state lock can't have
   1559     # been released.
-> 1560     assert tlock is not None
   1561     assert tlock.locked()
   1562     tlock.release()

(Pdbr) n
> /usr/lib64/python3.11/threading.py(1561)_shutdown()
   1559     # been released.
   1560     assert tlock is not None
-> 1561     assert tlock.locked()
   1562     tlock.release()
   1563     _main_thread._stop()

(Pdbr) n
> /usr/lib64/python3.11/threading.py(1562)_shutdown()
   1560     assert tlock is not None
   1561     assert tlock.locked()
-> 1562     tlock.release()
   1563     _main_thread._stop()
   1564

(Pdbr) n
> /usr/lib64/python3.11/threading.py(1563)_shutdown()
   1561     assert tlock.locked()
   1562     tlock.release()
-> 1563     _main_thread._stop()
   1564
   1565     # Call registered threading atexit functions before threads are joined.

(Pdbr) n
> /usr/lib64/python3.11/threading.py(1567)_shutdown()
   1565     # Call registered threading atexit functions before threads are joined.
   1566     # Order is reversed, similar to atexit.
-> 1567     for atexit_call in reversed(_threading_atexits):
   1568         atexit_call()
   1569

(Pdbr) n
> /usr/lib64/python3.11/threading.py(1568)_shutdown()
   1566     # Order is reversed, similar to atexit.
   1567     for atexit_call in reversed(_threading_atexits):
-> 1568         atexit_call()
   1569
   1570     # Join all non-deamon threads

(Pdbr) n
> /usr/lib64/python3.11/threading.py(1567)_shutdown()
   1565     # Call registered threading atexit functions before threads are joined.
   1566     # Order is reversed, similar to atexit.
-> 1567     for atexit_call in reversed(_threading_atexits):
   1568         atexit_call()
   1569

Exception ignored in: <module 'threading' from '/usr/lib64/python3.11/threading.py'>
Traceback (most recent call last):
  File "/usr/lib64/python3.11/threading.py", line 1567, in _shutdown
    for atexit_call in reversed(_threading_atexits):
  File "/usr/lib64/python3.11/bdb.py", line 90, in trace_dispatch
    return self.dispatch_line(frame)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.11/bdb.py", line 114, in dispatch_line
    self.user_line(frame)
  File "/usr/lib64/python3.11/pdb.py", line 325, in user_line
    self.interaction(frame, None)
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/IPython/core/debugger.py", line 442, in interaction
    OldPdb.interaction(self, frame, traceback)
  File "/usr/lib64/python3.11/pdb.py", line 419, in interaction
    self._cmdloop()
  File "/usr/lib64/python3.11/pdb.py", line 385, in _cmdloop
    self.cmdloop()
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/IPython/terminal/debugger.py", line 116, in cmdloop
    line = self.thread_executor.submit(self.pt_app.prompt).result()
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.11/concurrent/futures/thread.py", line 167, in submit
    raise RuntimeError('cannot schedule new futures after shutdown')
RuntimeError: cannot schedule new futures after shutdown
(py3_venv) [niroshen@norn19a napalm_getters]$
(py3_venv) [niroshen@norn19a napalm_getters]$
(py3_venv) [niroshen@norn19a napalm_getters]$
(py3_venv) [niroshen@norn19a napalm_getters]$
(py3_venv) [niroshen@norn19a napalm_getters]$
(py3_venv) [niroshen@norn19a napalm_getters]$
(py3_venv) [niroshen@norn19a napalm_getters]$ cd ..
(py3_venv) [niroshen@norn19a class3]$ ls
inventory_filtering   my_terminal_logs  netmiko_textfsm  resolution_and_preference_extras
inventory_preference  napalm_getters    nornir_pdb
(py3_venv) [niroshen@norn19a class3]$
(py3_venv) [niroshen@norn19a class3]$
(py3_venv) [niroshen@norn19a class3]$ ls -l my_terminal_logs/
total 252
-rw-r--r--. 1 niroshen niroshen  23548 Sep 13 02:11 02_inventory_resolution.log
-rw-r--r--. 1 niroshen niroshen  13317 Sep 13 20:41 03_inventory_filtering.log
-rw-r--r--. 1 niroshen niroshen   9839 Sep 14 03:01 04_resolution_and_preference_extras.log
-rw-r--r--. 1 niroshen niroshen  45774 Sep 14 06:32 05_nornir_pdb.log
-rw-r--r--. 1 niroshen niroshen 154015 Sep 21 06:12 0607_netmiko_textfsm.log
(py3_venv) [niroshen@norn19a class3]$ vi my_terminal_logs/08_napalm_getters.log

