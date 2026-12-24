from nornir import InitNornir
from nornir.core.task import Result
from nornir_utils.plugins.functions import print_result
from nornir_netmiko import netmiko_send_command


def my_task(task):
    changed = False
    cmd_mapper = {
        "ios": "show version | inc uptime",
        "eos": "show version | inc Uptime",
        "nxos": "show version | inc uptime",
        "junos": "show system uptime | match System",
    }
    host = task.host
    platform = host.platform
    cmd = cmd_mapper[platform]
    task_result = task.run(task=netmiko_send_command, command_string=cmd)
    # avoid entering the pdbr while parallel or multi thread option is enabled on nornir runner.
    #import pdbr; pdbr.set_trace()
    return Result(host=task.host, changed=changed, failed=False, result="ran command", task_result=task_result)


def main():
    nr = InitNornir(
        config_file="config.yaml",
        logging={"enabled": False},
        #runner={"plugin": "serial"},
        runner={"plugin": "threaded", "options": {"num_workers": 15}},
    )
    #nr = nr.filter(name="srx2")
    #import pdbr; pdbr.set_trace()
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

