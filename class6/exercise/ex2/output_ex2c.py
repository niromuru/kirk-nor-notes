
(py3_venv) [niroshen@norn19a ex2]$ cp ex2b.py ex2c.py
(py3_venv) [niroshen@norn19a ex2]$ vi ex2c.py
(py3_venv) [niroshen@norn19a ex2]$
(py3_venv) [niroshen@norn19a ex2]$ vsy ex2c.py
-bash: vsy: command not found
(py3_venv) [niroshen@norn19a ex2]$ cat
^C
(py3_venv) [niroshen@norn19a ex2]$ cat ex2c.py
from nornir import InitNornir
from nornir_jinja2.plugins.tasks import template_file
from nornir_jinja2.plugins.tasks import template_string  # noqa
from nornir.core.filter import F
from nornir_utils.plugins.functions import print_result
from nornir.core.exceptions import NornirSubTaskError
from nornir.core.task import Result

def my_task(task):
    #import pdbr; pdbr.set_trace()
    try:
        render = task.run(
            task=template_file, template="nxos.j2", path=".", **task.host
        )
    except NornirSubTaskError:i
        task.results.pop()
        msg = "Encountered Jinja2 error"
        return Result(
            changed=False,
            diff=None,
            result=msg,
            host=task.host,
            failed=False,
            exception=None,
        )

    #print(render[0].result)


def main():
    #nr = InitNornir(config_file="config.yaml", logging={"enabled": False})
    nr = InitNornir(
        config_file="config.yaml",
        runner={"plugin": "serial", "options": {}}
    )

    nr = nr.filter(F(groups__contains="nxos"))
    #import pdbr; pdbr.set_trace()

    agg_result = nr.run(task=my_task)
    print_result(agg_result)


if __name__ == "__main__":
    main()

(py3_venv) [niroshen@norn19a ex2]$ python ex2c.py
  File "/home/niroshen/kirk-nor-notes/class6/exercise/ex2/ex2c.py", line 16
    task.results.pop()
IndentationError: unexpected indent
(py3_venv) [niroshen@norn19a ex2]$ vi ex2c.py
(py3_venv) [niroshen@norn19a ex2]$ python ex2c.py
my_task*************************************************************************
* nxos1 ** changed : False *****************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
Encountered Jinja2 error
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* nxos2 ** changed : False *****************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
Encountered Jinja2 error
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(py3_venv) [niroshen@norn19a ex2]$
(py3_venv) [niroshen@norn19a ex2]$
(py3_venv) [niroshen@norn19a ex2]$ ls
config.yaml  ex2b.py  hosts.yaml    nxos.j2     output_ex2a.txt
ex2a.py      ex2c.py  kirk_ex2b.py  output.txt  output_ex2b.txt
(py3_venv) [niroshen@norn19a ex2]$ cat hosts.yaml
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
    data:
#     loopbacks:
#       - id: 123
#         description: nxos-1 ntp source1
#         ip: 1.2.3.1
#         mask: 255.255.255.255
#       - id: 124
#         description: nxos-1 ntp source2
#         ip: 1.2.4.1
#         mask: 255.255.255.255
#       - id: 125
#         description: nxos-1 ntp source3
#         ip: 1.2.5.1
#         mask: 255.255.255.255

nxos2:
    hostname: nxos2.lasthop.io
    groups:
      - nxos
    data:
#     loopbacks:
#       - id: 123
#         description: nxos-2 ntp source1
#         ip: 1.2.3.1
#         mask: 255.255.255.255
#       - id: 124
#         description: nxos-1 ntp source2
#         ip: 1.2.4.1
#         mask: 255.255.255.255
#       - id: 125
#         description: nxos-1 ntp source3
#         ip: 1.2.5.1
#         mask: 255.255.255.255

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
(py3_venv) [niroshen@norn19a ex2]$ cat config.yaml
runner:
  plugin: threaded
  options:
    num_workers: 10

inventory:
  plugin: SimpleInventory
  options:
    host_file: "hosts.yaml"
    group_file: "~/nornir_inventory/groups.yaml"
    defaults_file: "~/nornir_inventory/defaults.yaml"

logging:
  enabled: True
  level: INFO
  log_file: output.txt
  to_console: False
(py3_venv) [niroshen@norn19a ex2]$ cat ex2c.py
from nornir import InitNornir
from nornir_jinja2.plugins.tasks import template_file
from nornir_jinja2.plugins.tasks import template_string  # noqa
from nornir.core.filter import F
from nornir_utils.plugins.functions import print_result
from nornir.core.exceptions import NornirSubTaskError
from nornir.core.task import Result

def my_task(task):
    #import pdbr; pdbr.set_trace()
    try:
        render = task.run(
            task=template_file, template="nxos.j2", path=".", **task.host
        )
    except NornirSubTaskError:
        task.results.pop()
        msg = "Encountered Jinja2 error"
        return Result(
            changed=False,
            diff=None,
            result=msg,
            host=task.host,
            failed=False,
            exception=None,
        )

    #print(render[0].result)


def main():
    #nr = InitNornir(config_file="config.yaml", logging={"enabled": False})
    nr = InitNornir(
        config_file="config.yaml",
        runner={"plugin": "serial", "options": {}}
    )

    nr = nr.filter(F(groups__contains="nxos"))
    #import pdbr; pdbr.set_trace()

    agg_result = nr.run(task=my_task)
    print_result(agg_result)


if __name__ == "__main__":
    main()

(py3_venv) [niroshen@norn19a ex2]$
(py3_venv) [niroshen@norn19a ex2]$
(py3_venv) [niroshen@norn19a ex2]$ python ex2c.py
my_task*************************************************************************
* nxos1 ** changed : False *****************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
Encountered Jinja2 error
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* nxos2 ** changed : False *****************************************************
vvvv my_task ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
Encountered Jinja2 error
^^^^ END my_task ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(py3_venv) [niroshen@norn19a ex2]$ vi ex2c.py
(py3_venv) [niroshen@norn19a ex2]$ cat ex2c.py
from nornir import InitNornir
from nornir_jinja2.plugins.tasks import template_file
from nornir_jinja2.plugins.tasks import template_string  # noqa
from nornir.core.filter import F
from nornir_utils.plugins.functions import print_result
from nornir.core.exceptions import NornirSubTaskError
from nornir.core.task import Result

def my_task(task):
    #import pdbr; pdbr.set_trace()
    try:
        render = task.run(
            task=template_file, template="nxos.j2", path=".", **task.host
        )
    except NornirSubTaskError:
        task.results.pop()
        msg = "Encountered Jinja2 error"
        return Result(
            changed=False,
            diff=None,
            result=msg,
            host=task.host,
            failed=False,
            exception=None,
        )

    #print(render[0].result)


def main():
    #nr = InitNornir(config_file="config.yaml", logging={"enabled": False})
    nr = InitNornir(
        config_file="config.yaml",
        runner={"plugin": "serial", "options": {}}
    )

    nr = nr.filter(F(groups__contains="nxos"))
    #import pdbr; pdbr.set_trace()

    agg_result = nr.run(task=my_task)
    import pdbr; pdbr.set_trace()
    print_result(agg_result)


if __name__ == "__main__":
    main()

(py3_venv) [niroshen@norn19a ex2]$
(py3_venv) [niroshen@norn19a ex2]$
(py3_venv) [niroshen@norn19a ex2]$ ### enabled debugging after agg_result
(py3_venv) [niroshen@norn19a ex2]$
(py3_venv) [niroshen@norn19a ex2]$
(py3_venv) [niroshen@norn19a ex2]$ python ex2c.py
> /home/niroshen/kirk-nor-notes/class6/exercise/ex2/ex2c.py(42)main()
     40     agg_result = nr.run(task=my_task)
     41     import pdbr; pdbr.set_trace()
---> 42     print_result(agg_result)
     43
     44

(Pdbr) li
*** NameError: name 'li' is not defined
(Pdbr) l
  37     nr = nr.filter(F(groups__contains="nxos"))
  38     #import pdbr; pdbr.set_trace()
  39
  40     agg_result = nr.run(task=my_task)
  41     import pdbr; pdbr.set_trace()
❱ 42     print_result(agg_result)
  43
  44
  45 if __name__ == "__main__":
  46     main()
  47
(Pdbr) dir()
['agg_result', 'nr', 'pdbr']
(Pdbr) agg_result
AggregatedResult (my_task): {'nxos1': MultiResult: [Result: "my_task"], 'nxos2': MultiResult:
[Result: "my_task"]}
(Pdbr) agg_result["nxos2"]
MultiResult: [Result: "my_task"]
(Pdbr) agg_result["nxos2"] .failed
False
(Pdbr) quit()
Traceback (most recent call last):
  File "/home/niroshen/kirk-nor-notes/class6/exercise/ex2/ex2c.py", line 46, in <module>
    main()
  File "/home/niroshen/kirk-nor-notes/class6/exercise/ex2/ex2c.py", line 42, in main
    print_result(agg_result)
    ^^^^^^^^^^^^
  File "/usr/lib64/python3.11/bdb.py", line 90, in trace_dispatch
    return self.dispatch_line(frame)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.11/bdb.py", line 115, in dispatch_line
    if self.quitting: raise BdbQuit
                      ^^^^^^^^^^^^^
bdb.BdbQuit
(py3_venv) [niroshen@norn19a ex2]$
(py3_venv) [niroshen@norn19a ex2]$
(py3_venv) [niroshen@norn19a ex2]$
(py3_venv) [niroshen@norn19a ex2]$
(py3_venv) [niroshen@norn19a ex2]$ cat ex2c.py
from nornir import InitNornir
from nornir_jinja2.plugins.tasks import template_file
from nornir_jinja2.plugins.tasks import template_string  # noqa
from nornir.core.filter import F
from nornir_utils.plugins.functions import print_result
from nornir.core.exceptions import NornirSubTaskError
from nornir.core.task import Result

def my_task(task):
    #import pdbr; pdbr.set_trace()
    try:
        render = task.run(
            task=template_file, template="nxos.j2", path=".", **task.host
        )
    except NornirSubTaskError:
        task.results.pop()
        msg = "Encountered Jinja2 error"
        return Result(
            changed=False,
            diff=None,
            result=msg,
            host=task.host,
            failed=False,
            exception=None,
        )

    #print(render[0].result)


def main():
    #nr = InitNornir(config_file="config.yaml", logging={"enabled": False})
    nr = InitNornir(
        config_file="config.yaml",
        runner={"plugin": "serial", "options": {}}
    )

    nr = nr.filter(F(groups__contains="nxos"))
    #import pdbr; pdbr.set_trace()

    agg_result = nr.run(task=my_task)
    import pdbr; pdbr.set_trace()
    print_result(agg_result)


if __name__ == "__main__":
    main()

(py3_venv) [niroshen@norn19a ex2]$
(py3_venv) [niroshen@norn19a ex2]$
(py3_venv) [niroshen@norn19a ex2]$

