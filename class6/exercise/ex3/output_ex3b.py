
(py3_venv) [niroshen@norn19a ex3]$ ls
config.yaml  kirk_ex3a.py  output.txt  output_kirk_ex3a.py
(py3_venv) [niroshen@norn19a ex3]$ cat config.yaml
runner:
  plugin: threaded
  options:
    num_workers: 10

inventory:
  plugin: SimpleInventory
  options:
    host_file: "~/nornir_inventory/hosts.yaml"
    group_file: "~/nornir_inventory/groups.yaml"
    defaults_file: "~/nornir_inventory/defaults.yaml"

logging:
  enabled: True
  level: INFO
  log_file: output.txt
  to_console: False
(py3_venv) [niroshen@norn19a ex3]$ vi config.yaml
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$ cat config.yaml
runner:
  plugin: threaded
  options:
    num_workers: 10

inventory:
  plugin: SimpleInventory
  options:
    host_file: "~/nornir_inventory/hosts.yaml"
    group_file: "~/nornir_inventory/groups.yaml"
    defaults_file: "~/nornir_inventory/defaults.yaml"

logging:
  enabled: True
  level: DEBUG
  log_file: output.txt
  to_console: False
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$ ls
config.yaml  kirk_ex3a.py  output.txt  output_kirk_ex3a.py
(py3_venv) [niroshen@norn19a ex3]$ cat output.txt
2026-12-31 03:32:47,020 -  nornir.core -     INFO -        run() - Running task 'netmiko_send_command' with args {'command_string': 'show mac address-table'} on 4 hosts
2026-12-31 03:34:57,271 -  nornir.core -     INFO -        run() - Running task 'netmiko_send_command' with args {'command_string': 'show mac address-table'} on 4 hosts
2026-12-31 03:40:05,248 -  nornir.core -     INFO -        run() - Running task 'netmiko_send_command' with args {'command_string': 'show mac address-table'} on 4 hosts
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$ ls
config.yaml  kirk_ex3a.py  output.txt  output_kirk_ex3a.py
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$ cp kirk_ex3a.py ex3b.py
(py3_venv) [niroshen@norn19a ex3]$ vi ex3b.py
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$ python ex3b.py
(py3_venv) [niroshen@norn19a ex3]$ cat output.txt
2026-12-31 03:32:47,020 -  nornir.core -     INFO -        run() - Running task 'netmiko_send_command' with args {'command_string': 'show mac address-table'} on 4 hosts
2026-12-31 03:34:57,271 -  nornir.core -     INFO -        run() - Running task 'netmiko_send_command' with args {'command_string': 'show mac address-table'} on 4 hosts
2026-12-31 03:40:05,248 -  nornir.core -     INFO -        run() - Running task 'netmiko_send_command' with args {'command_string': 'show mac address-table'} on 4 hosts
2026-12-31 03:44:22,536 -       nornir -     INFO -   <module>() - Test message
2026-12-31 03:44:22,536 -       nornir -     INFO -   <module>() - Test message
2026-12-31 03:44:22,536 -       nornir -     INFO -   <module>() - Test message
2026-12-31 03:44:22,536 -       nornir -     INFO -   <module>() - Test message
2026-12-31 03:44:22,536 -       nornir - CRITICAL -   <module>() - Super critical
2026-12-31 03:44:22,536 -       nornir -    ERROR -   <module>() - Super error
2026-12-31 03:44:22,537 -       nornir -    DEBUG -   <module>() - Hello!!!
2026-12-31 03:44:22,537 -       nornir -  WARNING -   <module>() - Foo
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$ cat ex3b.py
import logging
from nornir import InitNornir

logger = logging.getLogger("nornir")


nr = InitNornir(config_file="config.yaml")
logger.info("Test message")
logger.info("Test message")
logger.info("Test message")
logger.info("Test message")

logger.critical("Super critical")
logger.error("Super error")
logger.level = 10
logger.debug("Hello!!!")
logger.warning("Foo")

(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$
(py3_venv) [niroshen@norn19a ex3]$ vi output_ex3b.py

