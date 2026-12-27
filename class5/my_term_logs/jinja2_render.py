
(py3_venv) [niroshen@norn19a class5]$ ls
additional_data  closing_conns  connection_options  generic_inventory_data  jinja2_config  jinja2_render  my_term_logs
(py3_venv) [niroshen@norn19a class5]$ cd jinja2_render/
(py3_venv) [niroshen@norn19a jinja2_render]$ ls
config.yaml  hosts.yaml  interfaces.j2  jinja_part1.txt  nornir_jinja2_test.py
(py3_venv) [niroshen@norn19a jinja2_render]$ cat config.yaml
inventory:
  plugin: SimpleInventory
  options:
    host_file: "hosts.yaml"
    group_file: "~/nornir_inventory/groups.yaml"
    defaults_file: "~/nornir_inventory/defaults.yaml"
(py3_venv) [niroshen@norn19a jinja2_render]$ cat hosts.yaml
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
    data:
      interfaces:
        GigabitEthernet0/0:
          state: no shut
          descr: very important interface
          vlan: 123
        GigabitEthernet0/1:
          state: shut
          descr: not important interface
          vlan: 1000
(py3_venv) [niroshen@norn19a jinja2_render]$
(py3_venv) [niroshen@norn19a jinja2_render]$
(py3_venv) [niroshen@norn19a jinja2_render]$ ls
config.yaml  hosts.yaml  interfaces.j2  jinja_part1.txt  nornir_jinja2_test.py
(py3_venv) [niroshen@norn19a jinja2_render]$ cat interfaces.j2
{% for interface, data in interfaces.items() %}
interface {{ interface }}
 description {{ data.descr }}
 switchport access vlan {{ data.vlan }}
 switchport mode access
 {{ data.state }}
{% endfor %}
(py3_venv) [niroshen@norn19a jinja2_render]$
(py3_venv) [niroshen@norn19a jinja2_render]$
(py3_venv) [niroshen@norn19a jinja2_render]$
(py3_venv) [niroshen@norn19a jinja2_render]$
(py3_venv) [niroshen@norn19a jinja2_render]$ ls
config.yaml  hosts.yaml  interfaces.j2  jinja_part1.txt  nornir_jinja2_test.py
(py3_venv) [niroshen@norn19a jinja2_render]$ ls jinja_part1.txt
jinja_part1.txt
(py3_venv) [niroshen@norn19a jinja2_render]$ vi nornir_jinja2_test.py
(py3_venv) [niroshen@norn19a jinja2_render]$ cat nornir_jinja2_test.py
from nornir import InitNornir
from nornir_jinja2.plugins.tasks import template_file
from nornir_jinja2.plugins.tasks import template_string  # noqa


TEMPLATE_STR = """interface loopback{{ int_num }}
  description {{ descr | reverse }}
  no shut"""


def my_task(task):
    # import pdbr; pdbr.set_trace()
    result = task.run(
        task=template_file, template="interfaces.j2", path=".", **task.host
    )
    print(result[0].result)


def main():
    nr = InitNornir(config_file="config.yaml", logging={"enabled": False})
    nr = nr.filter(name="srx2")
    # import pdbr; pdbr.set_trace()
    # result = nr.run(task=template_string, template=TEMPLATE_STR, int_num="1234", descr="loopy")

    # This step requires host.interfaces in interfaces.j2
    # result = nr.run(task=template_file, template="interfaces.j2", path=".")

    nr.run(task=my_task)


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a jinja2_render]$ vi nornir_jinja2_test1.py
(py3_venv) [niroshen@norn19a jinja2_render]$ python nornir_jinja2_test1.py
Host 'srx2': task 'template_file' failed with traceback:
Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py", line 102, in start
    r = self.task(self, **self.params)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir_jinja2/plugins/tasks/template_file.py", line 54, in template_file
    text = t.render(host=task.host, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/jinja2/environment.py", line 1295, in render
    self.environment.handle_exception()
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/jinja2/environment.py", line 942, in handle_exception
    raise rewrite_traceback_stack(source=source)
  File "interfaces.j2", line 1, in top-level template code
    {% for interface, data in interfaces.items() %}
    ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/jinja2/environment.py", line 490, in getattr
    return getattr(obj, attribute)
           ^^^^^^^^^^^^^^^^^^^^^^^
jinja2.exceptions.UndefinedError: 'interfaces' is undefined

Traceback (most recent call last):
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/core/task.py", line 102, in start
    r = self.task(self, **self.params)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir_jinja2/plugins/tasks/template_file.py", line 54, in template_file
    text = t.render(host=task.host, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/jinja2/environment.py", line 1295, in render
    self.environment.handle_exception()
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/jinja2/environment.py", line 942, in handle_exception
    raise rewrite_traceback_stack(source=source)
  File "interfaces.j2", line 1, in top-level template code
    {% for interface, data in interfaces.items() %}
    ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/jinja2/environment.py", line 490, in getattr
    return getattr(obj, attribute)
           ^^^^^^^^^^^^^^^^^^^^^^^
jinja2.exceptions.UndefinedError: 'interfaces' is undefined

(py3_venv) [niroshen@norn19a jinja2_render]$
(py3_venv) [niroshen@norn19a jinja2_render]$
(py3_venv) [niroshen@norn19a jinja2_render]$
(py3_venv) [niroshen@norn19a jinja2_render]$ vi nornir_jinja2_test1.py
(py3_venv) [niroshen@norn19a jinja2_render]$ python nornir_jinja2_test1.py
interface loopback1234
  description ypool
  no shut
(py3_venv) [niroshen@norn19a jinja2_render]$
(py3_venv) [niroshen@norn19a jinja2_render]$
(py3_venv) [niroshen@norn19a jinja2_render]$
(py3_venv) [niroshen@norn19a jinja2_render]$ mv nornir_jinja2_test nornir_jinja2_test2.py
mv: cannot stat 'nornir_jinja2_test': No such file or directory
(py3_venv) [niroshen@norn19a jinja2_render]$ ls
config.yaml  hosts.yaml  interfaces.j2  jinja_part1.txt  nornir_jinja2_test.py  nornir_jinja2_test1.py
(py3_venv) [niroshen@norn19a jinja2_render]$ mv nornir_jinja2_test.py nornir_jinja2_test2.py
(py3_venv) [niroshen@norn19a jinja2_render]$ ls
config.yaml  hosts.yaml  interfaces.j2  jinja_part1.txt  nornir_jinja2_test1.py  nornir_jinja2_test2.py
(py3_venv) [niroshen@norn19a jinja2_render]$ vi nornir_jinja2_test2.py
(py3_venv) [niroshen@norn19a jinja2_render]$
(py3_venv) [niroshen@norn19a jinja2_render]$
(py3_venv) [niroshen@norn19a jinja2_render]$
(py3_venv) [niroshen@norn19a jinja2_render]$ python nornir_jinja2_test2.py
interface GigabitEthernet0/0
 description very important interface
 switchport access vlan 123
 switchport mode access
 no shut
interface GigabitEthernet0/1
 description not important interface
 switchport access vlan 1000
 switchport mode access
 shut

(py3_venv) [niroshen@norn19a jinja2_render]$
(py3_venv) [niroshen@norn19a jinja2_render]$
(py3_venv) [niroshen@norn19a jinja2_render]$
(py3_venv) [niroshen@norn19a jinja2_render]$ cat nornir_jinja2_test2.py
from nornir import InitNornir
from nornir_jinja2.plugins.tasks import template_file
from nornir_jinja2.plugins.tasks import template_string  # noqa




def my_task(task):
    # import pdbr; pdbr.set_trace()
    result = task.run(
        task=template_file, template="interfaces.j2", path=".", **task.host
    )
    print(result[0].result)


def main():
    nr = InitNornir(config_file="config.yaml", logging={"enabled": False})
    nr = nr.filter(name="srx2")
    # import pdbr; pdbr.set_trace()

    nr.run(task=my_task)


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a jinja2_render]$ cat nornir_jinja2_test1.py
from nornir import InitNornir
from nornir_jinja2.plugins.tasks import template_file
from nornir_jinja2.plugins.tasks import template_string  # noqa


TEMPLATE_STR = """interface loopback{{ int_num }}
  description {{ descr | reverse }}
  no shut"""




def main():
    nr = InitNornir(config_file="config.yaml", logging={"enabled": False})
    nr = nr.filter(name="srx2")
    # import pdbr; pdbr.set_trace()
    result = nr.run(task=template_string, template=TEMPLATE_STR, int_num="1234", descr="loopy")

    print(result['srx2'][0].result)


if __name__ == "__main__":
    main()

(py3_venv) [niroshen@norn19a jinja2_render]$ cat hosts.yaml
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
    data:
      interfaces:
        GigabitEthernet0/0:
          state: no shut
          descr: very important interface
          vlan: 123
        GigabitEthernet0/1:
          state: shut
          descr: not important interface
          vlan: 1000
(py3_venv) [niroshen@norn19a jinja2_render]$ cat interfaces.j2
{% for interface, data in interfaces.items() %}
interface {{ interface }}
 description {{ data.descr }}
 switchport access vlan {{ data.vlan }}
 switchport mode access
 {{ data.state }}
{% endfor %}
(py3_venv) [niroshen@norn19a jinja2_render]$
(py3_venv) [niroshen@norn19a jinja2_render]$
(py3_venv) [niroshen@norn19a jinja2_render]$
(py3_venv) [niroshen@norn19a jinja2_render]$
(py3_venv) [niroshen@norn19a jinja2_render]$

