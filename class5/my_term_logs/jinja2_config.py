
(py3_venv) [niroshen@norn19a class5]$
(py3_venv) [niroshen@norn19a class5]$ cd jinja2_config/
(py3_venv) [niroshen@norn19a jinja2_config]$ ls
config.yaml  configs  hosts.yaml  nornir_jinja2_test.py  templates
(py3_venv) [niroshen@norn19a jinja2_config]$ cat config.yaml
inventory:
  plugin: SimpleInventory
  options:
    host_file: "hosts.yaml"
    group_file: "~/nornir_inventory/groups.yaml"
    defaults_file: "~/nornir_inventory/defaults.yaml"

runner:
  plugin: serial
(py3_venv) [niroshen@norn19a jinja2_config]$ ls configs
ios
(py3_venv) [niroshen@norn19a jinja2_config]$ ls configs/ios
cisco3_interfaces  cisco4_interfaces
(py3_venv) [niroshen@norn19a jinja2_config]$ ls configs/ios/cisco3_interfaces
configs/ios/cisco3_interfaces
(py3_venv) [niroshen@norn19a jinja2_config]$ cat configs/ios/cisco3_interfaces
interface loopback123
 description ntp source loopback
 no shut
interface loopback10
 description primary loopback
 no shut
(py3_venv) [niroshen@norn19a jinja2_config]$ cat configs/ios/cisco4_interfaces
interface loopback93
 description legacy; delete
 shut
(py3_venv) [niroshen@norn19a jinja2_config]$ ls
config.yaml  configs  hosts.yaml  nornir_jinja2_test.py  templates
(py3_venv) [niroshen@norn19a jinja2_config]$ cat hosts.yaml
---
cisco3:
    hostname: cisco3.lasthop.io
    groups:
      - ios
    data:
      interfaces:
        loopback123:
          state: no shut
          descr: ntp source loopback
        loopback10:
          state: no shut
          descr: primary loopback

cisco4:
    hostname: cisco4.lasthop.io
    groups:
      - ios
    data:
      interfaces:
        loopback93:
          state: shut
          descr: legacy; delete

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
(py3_venv) [niroshen@norn19a jinja2_config]$ ls templates/ios/
interfaces.j2
(py3_venv) [niroshen@norn19a jinja2_config]$ cat templates/ios/interfaces.j2
{% for interface, data in interfaces.items() %}
interface {{ interface }}
 description {{ data.descr }}
 {{ data.state }}
{% endfor %}
(py3_venv) [niroshen@norn19a jinja2_config]$ ls
config.yaml  configs  hosts.yaml  nornir_jinja2_test.py  templates
(py3_venv) [niroshen@norn19a jinja2_config]$ cat nornir_jinja2_test.py
from nornir import InitNornir
from nornir.core.filter import F
from nornir_utils.plugins.functions import print_result
from nornir_jinja2.plugins.tasks import template_file
from nornir_utils.plugins.tasks.files import write_file
from nornir_napalm.plugins.tasks import napalm_configure


def render_configs(task):
    template_path = f"templates/{task.host.platform}/"
    template = "interfaces.j2"
    result = task.run(
        task=template_file, template=template, path=template_path, **task.host
    )
    rendered_config = result[0].result
    task.host["rendered_config"] = rendered_config


def write_configs(task):
    cfg_path = f"configs/{task.host.platform}/"
    filename = f"{cfg_path}{task.host.name}_interfaces"
    content = task.host["rendered_config"]
    task.run(task=write_file, filename=filename, content=content)


def deploy_configs(task):
    filename = f"configs/{task.host.platform}/{task.host.name}_interfaces"
    with open(filename, "r") as f:
        cfg = f.read()
    result = task.run(task=napalm_configure, configuration=cfg)
    return result


def main():
    nr = InitNornir(config_file="config.yaml", logging={"enabled": False})
    nr = nr.filter(F(groups__contains="ios"))
    render_result = nr.run(task=render_configs)
    print_result(render_result)
    write_result = nr.run(task=write_configs)
    print_result(write_result)
    deploy_result = nr.run(task=deploy_configs)
    print_result(deploy_result)


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a jinja2_config]$
(py3_venv) [niroshen@norn19a jinja2_config]$
(py3_venv) [niroshen@norn19a jinja2_config]$ vi nornir_jinja2_test.py
(py3_venv) [niroshen@norn19a jinja2_config]$ python nornir_jinja2_test.py

cisco3
Prining rendered_config
--------------------------------------------------------
interface loopback123
 description ntp source loopback
 no shut
interface loopback10
 description primary loopback
 no shut


cisco4
Prining rendered_config
--------------------------------------------------------
interface loopback93
 description legacy; delete
 shut

render_configs******************************************************************
* cisco3 ** changed : False ****************************************************
vvvv render_configs ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
---- template_file ** changed : False ------------------------------------------ INFO
interface loopback123
 description ntp source loopback
 no shut
interface loopback10
 description primary loopback
 no shut

^^^^ END render_configs ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* cisco4 ** changed : False ****************************************************
vvvv render_configs ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
---- template_file ** changed : False ------------------------------------------ INFO
interface loopback93
 description legacy; delete
 shut

^^^^ END render_configs ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
write_configs*******************************************************************
* cisco3 ** changed : False ****************************************************
vvvv write_configs ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
---- write_file ** changed : False --------------------------------------------- INFO
^^^^ END write_configs ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* cisco4 ** changed : False ****************************************************
vvvv write_configs ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
---- write_file ** changed : False --------------------------------------------- INFO
^^^^ END write_configs ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
deploy_configs******************************************************************
* cisco3 ** changed : True *****************************************************
vvvv deploy_configs ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
MultiResult: [Result: "napalm_configure"]
---- napalm_configure ** changed : True ---------------------------------------- INFO
+interface loopback123
+ description ntp source loopback
- no shut
+interface loopback10
+ description primary loopback
- no shut
^^^^ END deploy_configs ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* cisco4 ** changed : True *****************************************************
vvvv deploy_configs ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
MultiResult: [Result: "napalm_configure"]
---- napalm_configure ** changed : True ---------------------------------------- INFO
+interface loopback93
+ description legacy; delete
+ shut
^^^^ END deploy_configs ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(py3_venv) [niroshen@norn19a jinja2_config]$ ls
config.yaml  configs  hosts.yaml  nornir_jinja2_test.py  templates
(py3_venv) [niroshen@norn19a jinja2_config]$ ls configs/ios
cisco3_interfaces  cisco4_interfaces
(py3_venv) [niroshen@norn19a jinja2_config]$ vi nornir_jinja2_test.py
(py3_venv) [niroshen@norn19a jinja2_config]$
(py3_venv) [niroshen@norn19a jinja2_config]$
(py3_venv) [niroshen@norn19a jinja2_config]$ history | grep netmiko
  231  cd netmiko_textfsm/
  277  cd netmiko_file_copy/
  297  netmiko-show --cmd "dir | test_file4.txt" cisco3
  298  netmiko-show --cmd "dir | inc test_file4.txt" cisco3
  299  netmiko-show --cmd "dir | inc test_file4.txt" cisco
  303  vi my_terminal_logs/netmiko_file_copy1.py
  308  cd netmiko_file_copy/
  318  netmiko-show --cmd "dir | inc test_file4.txt" arista
  319  netmiko-show --cmd "dir flash:/test_file4.txt" arista
  320  netmiko-show --cmd "dir bootflash:/test_file4.txt" nxos
  321  netmiko-show --cmd "dir bootflash:/test_file4.txt" junos
  322  netmiko-show --cmd "dir bootflash:/test_file4.txt" srx
  324  vi ../my_terminal_logs/netmiko_file_copy02.py
  326  mv ../my_terminal_logs/netmiko_file_copy1.py ../my_terminal_logs/netmiko_file_copy01.py
  337  cd netmiko_config/
  353  vi my_terminal_logs/netmiko_config.py
  386  history | grep netmiko
  387  netmiko-show --cmd "show run int lo123" arista
  407  cd netmiko_file_copy/
  538  cd netmiko_file_copy/
  550  cd netmiko_file_copy/
  658  cd netmiko_config/
  863  history | grep netmiko
  864  netmiko-show --cmd "show run vlan 35" nxos
  865  netmiko-show --cmd "show run vlan 35" arista
  866  netmiko-show --cmd "show run | sec vlan" arista
  870  netmiko-show --cmd "show run vlan 36" arista
  871  netmiko-show --cmd "show run vlan 36" nxos
 1096  history | grep netmiko
(py3_venv) [niroshen@norn19a jinja2_config]$ netmiko-show --cmd "show run int lo123" cisco3

╭─ cisco3 ────────────────────────────────╮
│                                         │
│                       ^                 │
│ % Invalid input detected at '^' marker. │
│                                         │
│                                         │
╰─────────────────────────────────────────╯

(py3_venv) [niroshen@norn19a jinja2_config]$ netmiko-show --cmd "show run int lo10" cisco3

╭─ cisco3 ────────────────────────────────╮
│                                         │
│                       ^                 │
│ % Invalid input detected at '^' marker. │
│                                         │
│                                         │
╰─────────────────────────────────────────╯

(py3_venv) [niroshen@norn19a jinja2_config]$ vi nornir_jinja2_test.py
(py3_venv) [niroshen@norn19a jinja2_config]$ cp nornir_jinja2_test.py nornir_jinja2_test2.py
(py3_venv) [niroshen@norn19a jinja2_config]$ vi nornir_jinja2_test2.py
(py3_venv) [niroshen@norn19a jinja2_config]$
(py3_venv) [niroshen@norn19a jinja2_config]$
(py3_venv) [niroshen@norn19a jinja2_config]$
(py3_venv) [niroshen@norn19a jinja2_config]$ python nornir_jinja2_test2.py

cisco3
Prining rendered_config
--------------------------------------------------------
interface loopback123
 description ntp source loopback
 no shut
interface loopback10
 description primary loopback
 no shut


cisco4
Prining rendered_config
--------------------------------------------------------
interface loopback93
 description legacy; delete
 shut

render_configs******************************************************************
* cisco3 ** changed : False ****************************************************
vvvv render_configs ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
---- template_file ** changed : False ------------------------------------------ INFO
interface loopback123
 description ntp source loopback
 no shut
interface loopback10
 description primary loopback
 no shut

^^^^ END render_configs ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* cisco4 ** changed : False ****************************************************
vvvv render_configs ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
---- template_file ** changed : False ------------------------------------------ INFO
interface loopback93
 description legacy; delete
 shut

^^^^ END render_configs ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
write_configs*******************************************************************
* cisco3 ** changed : False ****************************************************
vvvv write_configs ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
---- write_file ** changed : False --------------------------------------------- INFO
^^^^ END write_configs ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* cisco4 ** changed : False ****************************************************
vvvv write_configs ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
---- write_file ** changed : False --------------------------------------------- INFO
^^^^ END write_configs ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
vvvv cisco3: napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
+interface loopback123
+ description ntp source loopback
- no shut
+interface loopback10
+ description primary loopback
- no shut
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Commit these changes? [y/N]: y
vvvv cisco4: napalm_configure ** changed : True vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
+interface loopback93
+ description legacy; delete
+ shut
^^^^ END napalm_configure ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Commit these changes? [y/N]: y
deploy_configs******************************************************************
* cisco3 ** changed : True *****************************************************
vvvv deploy_configs ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
MultiResult: [Result: "napalm_configure"]
---- napalm_configure ** changed : True ---------------------------------------- INFO
+interface loopback123
+ description ntp source loopback
- no shut
+interface loopback10
+ description primary loopback
- no shut
---- napalm_configure ** changed : True ---------------------------------------- INFO
+interface loopback123
+ description ntp source loopback
- no shut
+interface loopback10
+ description primary loopback
- no shut
^^^^ END deploy_configs ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* cisco4 ** changed : True *****************************************************
vvvv deploy_configs ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
MultiResult: [Result: "napalm_configure"]
---- napalm_configure ** changed : True ---------------------------------------- INFO
+interface loopback93
+ description legacy; delete
+ shut
---- napalm_configure ** changed : True ---------------------------------------- INFO
+interface loopback93
+ description legacy; delete
+ shut
^^^^ END deploy_configs ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(py3_venv) [niroshen@norn19a jinja2_config]$
(py3_venv) [niroshen@norn19a jinja2_config]$
(py3_venv) [niroshen@norn19a jinja2_config]$
(py3_venv) [niroshen@norn19a jinja2_config]$ netmiko-show --cmd "show run int lo123" cisco3

╭─ cisco3 ─────────────────────────╮
│                                  │
│ Building configuration...        │
│                                  │
│ Current configuration : 77 bytes │
│ !                                │
│ interface Loopback123            │
│  description ntp source loopback │
│  no ip address                   │
│ end                              │
│                                  │
│                                  │
╰──────────────────────────────────╯

(py3_venv) [niroshen@norn19a jinja2_config]$ netmiko-show --cmd "show run int lo10" cisco3

╭─ cisco3 ─────────────────────────╮
│                                  │
│ Building configuration...        │
│                                  │
│ Current configuration : 73 bytes │
│ !                                │
│ interface Loopback10             │
│  description primary loopback    │
│  no ip address                   │
│ end                              │
│                                  │
│                                  │
╰──────────────────────────────────╯

(py3_venv) [niroshen@norn19a jinja2_config]$ netmiko-show --cmd "show run int lo93" cisco4

╭─ cisco4 ─────────────────────────╮
│                                  │
│ Building configuration...        │
│                                  │
│ Current configuration : 81 bytes │
│ !                                │
│ interface Loopback93             │
│  description legacy; delete      │
│  no ip address                   │
│  shutdown                        │
│ end                              │
│                                  │
│                                  │
╰──────────────────────────────────╯

(py3_venv) [niroshen@norn19a jinja2_config]$
(py3_venv) [niroshen@norn19a jinja2_config]$
(py3_venv) [niroshen@norn19a jinja2_config]$ cat nornir_jinja2_test2.py
from nornir import InitNornir
from nornir.core.filter import F
from nornir_utils.plugins.functions import print_result
from nornir_jinja2.plugins.tasks import template_file
from nornir_utils.plugins.tasks.files import write_file
from nornir_napalm.plugins.tasks import napalm_configure


def render_configs(task):
    template_path = f"templates/{task.host.platform}/"
    template = "interfaces.j2"
    result = task.run(
        task=template_file, template=template, path=template_path, **task.host
    )
    rendered_config = result[0].result
    print()
    print(task.host)
    print('Prining rendered_config')
    print("-" * 56)
    print(rendered_config)
    task.host["rendered_config"] = rendered_config


def write_configs(task):
    cfg_path = f"configs/{task.host.platform}/"
    filename = f"{cfg_path}{task.host.name}_interfaces"
    content = task.host["rendered_config"]
    task.run(task=write_file, filename=filename, content=content)


def deploy_configs(task):
    filename = f"configs/{task.host.platform}/{task.host.name}_interfaces"
    with open(filename, "r") as f:
        cfg = f.read()
    dry_result = task.run(task=napalm_configure, configuration=cfg, dry_run=True)
    print_result(dry_result, vars=["diff"])

    if dry_result.failed:
        print("One or more hosts failed during dry-run. Aborting commit.")
        sys.exit(1)

    confirm = input("Commit these changes? [y/N]: ").strip().lower()
    if confirm not in ("y", "yes"):
        print("Commit cancelled.")
        return


    result = task.run(task=napalm_configure, configuration=cfg, dry_run=False)
    return result


def main():
    nr = InitNornir(config_file="config.yaml", logging={"enabled": False})
    nr = nr.filter(F(groups__contains="ios"))
    render_result = nr.run(task=render_configs)
    print_result(render_result)
    write_result = nr.run(task=write_configs)
    print_result(write_result)
    deploy_result = nr.run(task=deploy_configs)
    print_result(deploy_result)


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a jinja2_config]$ vi nornir_jinja2_test1.py
(py3_venv) [niroshen@norn19a jinja2_config]$ ls
config.yaml  configs  hosts.yaml  nornir_jinja2_test.py  nornir_jinja2_test2.py  templates
(py3_venv) [niroshen@norn19a jinja2_config]$ vi nornir_jinja2_test.py
(py3_venv) [niroshen@norn19a jinja2_config]$
(py3_venv) [niroshen@norn19a jinja2_config]$
(py3_venv) [niroshen@norn19a jinja2_config]$
(py3_venv) [niroshen@norn19a jinja2_config]$ vi nornir_jinja2_test.py
(py3_venv) [niroshen@norn19a jinja2_config]$
(py3_venv) [niroshen@norn19a jinja2_config]$
(py3_venv) [niroshen@norn19a jinja2_config]$
(py3_venv) [niroshen@norn19a jinja2_config]$ cat nornir_jinja2_test.py
from nornir import InitNornir
from nornir.core.filter import F
from nornir_utils.plugins.functions import print_result
from nornir_jinja2.plugins.tasks import template_file
from nornir_utils.plugins.tasks.files import write_file
from nornir_napalm.plugins.tasks import napalm_configure


def render_configs(task):
    template_path = f"templates/{task.host.platform}/"
    template = "interfaces.j2"
    result = task.run(
        task=template_file, template=template, path=template_path, **task.host
    )
    rendered_config = result[0].result
    task.host["rendered_config"] = rendered_config


def write_configs(task):
    cfg_path = f"configs/{task.host.platform}/"
    filename = f"{cfg_path}{task.host.name}_interfaces"
    content = task.host["rendered_config"]
    task.run(task=write_file, filename=filename, content=content)


def deploy_configs(task):
    filename = f"configs/{task.host.platform}/{task.host.name}_interfaces"
    with open(filename, "r") as f:
        cfg = f.read()
    result = task.run(task=napalm_configure, configuration=cfg)
    #result = task.run(task=napalm_configure, configuration=cfg, dry_run=True)
    return result


def main():
    nr = InitNornir(config_file="config.yaml", logging={"enabled": False})
    nr = nr.filter(F(groups__contains="ios"))
    render_result = nr.run(task=render_configs)
    print_result(render_result)
    write_result = nr.run(task=write_configs)
    print_result(write_result)
    deploy_result = nr.run(task=deploy_configs)
    print_result(deploy_result)


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a jinja2_config]$ python nornir_jinja2_test.py
render_configs******************************************************************
* cisco3 ** changed : False ****************************************************
vvvv render_configs ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
---- template_file ** changed : False ------------------------------------------ INFO
interface loopback123
 description ntp source loopback
 no shut
interface loopback10
 description primary loopback
 no shut

^^^^ END render_configs ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* cisco4 ** changed : False ****************************************************
vvvv render_configs ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
---- template_file ** changed : False ------------------------------------------ INFO
interface loopback93
 description legacy; delete
 shut

^^^^ END render_configs ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
write_configs*******************************************************************
* cisco3 ** changed : False ****************************************************
vvvv write_configs ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
---- write_file ** changed : False --------------------------------------------- INFO
^^^^ END write_configs ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* cisco4 ** changed : False ****************************************************
vvvv write_configs ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
---- write_file ** changed : False --------------------------------------------- INFO
^^^^ END write_configs ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
deploy_configs******************************************************************
* cisco3 ** changed : True *****************************************************
vvvv deploy_configs ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
MultiResult: [Result: "napalm_configure"]
---- napalm_configure ** changed : True ---------------------------------------- INFO
+interface loopback123
- no shut
+interface loopback10
- no shut
^^^^ END deploy_configs ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* cisco4 ** changed : True *****************************************************
vvvv deploy_configs ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
MultiResult: [Result: "napalm_configure"]
---- napalm_configure ** changed : True ---------------------------------------- INFO
+interface loopback93
+ shut
^^^^ END deploy_configs ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(py3_venv) [niroshen@norn19a jinja2_config]$
(py3_venv) [niroshen@norn19a jinja2_config]$
(py3_venv) [niroshen@norn19a jinja2_config]$
(py3_venv) [niroshen@norn19a jinja2_config]$
(py3_venv) [niroshen@norn19a jinja2_config]$

