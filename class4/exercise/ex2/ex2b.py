from nornir import InitNornir
from nornir_netmiko import netmiko_file_transfer
from nornir_netmiko import netmiko_send_command
from nornir.core.filter import F
from nornir.core.task import Result


def read_file(task):
    changed = False
    #host = task.host
    cmd = f"more flash:/{task.host['file_name']}"
    task_result = task.run(task=netmiko_send_command, command_string=cmd)
    # avoid entering the pdbr while parallel or multi thread option is enabled on nornir runner.
    #import pdbr; pdbr.set_trace()
    return Result(host=task.host, changed=changed, failed=False, result="ran command", task_result=task_result)

def file_copy(task):
    # Obtain the group_name
    group_name = task.host.platform


    #import ipdb; ipdb.set_trace()
    base_file = task.host['file_name']
    print(f" printing base file name {base_file}")
    #import ipdb; ipdb.set_trace()
    source_file = f"{group_name}/{base_file}"
    dest_file = base_file

    # Transfer the file
    results = task.run(
        netmiko_file_transfer,
        source_file=source_file,
        dest_file=dest_file,
        overwrite_file=True,
        direction="put",
    )
    file_output = task.run(task=read_file)
    #import ipdb; ipdb.set_trace()
    print()
    print("-" * 40)
    print(task.host)
    print(source_file)
    print()
    if results[0].changed is False:
        print("File not transferred: correct file is already on the device")
    else:
        print("File transferred")

    if results[0].result is True:
        print("Remote file exists and is correct")
        print("\nPrinting output of file")
        print(file_output[1].result)
    print("-" * 40)
    print()


if __name__ == "__main__":

    nr = InitNornir(
        config_file="config.yaml",
        logging={"enabled": False},
        runner={"plugin": "serial"}
    )
    eos = nr.filter(F(platform__contains="eos"))
    results = eos.run(task=file_copy)

