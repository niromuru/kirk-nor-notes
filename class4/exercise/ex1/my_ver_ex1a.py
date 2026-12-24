from nornir import InitNornir
from nornir.core.task import Result
from nornir_utils.plugins.functions import print_result
from nornir_netmiko import netmiko_send_command


def my_task(task):
    changed = False

    if task.host.groups[0].name == "ios":
        cmd = "show version | inc uptime"
        task_result = task.run(task=netmiko_send_command, command_string=cmd)
        changed = True
    elif task.host.groups[0].name == "nxos":
        cmd = "show version | inc uptime"
        task_result = task.run(task=netmiko_send_command, command_string=cmd)
        changed = True
    elif task.host.groups[0].name == "junos":
        cmd = "show system uptime | match System"
        task_result = task.run(task=netmiko_send_command, command_string=cmd)
        changed = True
    elif task.host.groups[0].name == "eos":
        cmd = "show version | inc Uptime"
        task_result = task.run(task=netmiko_send_command, command_string=cmd)
        changed = True

    #import pdbr; pdbr.set_trace()
    return Result(host=task.host, changed=changed, failed=False, result="ran command", task_result=task_result)


def main():
    nr = InitNornir(
        config_file="config.yaml",
        logging={"enabled": False},
        runner={"plugin": "threaded", "options": {"num_workers": 15}},
    )
    #nr = nr.filter(name="srx2")
    result = nr.run(task=my_task)
    #print(result.host)
    #import pdbr; pdbr.set_trace()
    for k, v in result.items():
        print(k)
        print("-" * 50)
        print(v[0].result)
        print()
        print(v[0].task_result[0].result)
        print()
    #print_result(result)

    #import pdbr; pdbr.set_trace()

if __name__ == "__main__":
    main()

