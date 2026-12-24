from nornir import InitNornir
from nornir_netmiko import netmiko_file_transfer
from nornir.core.filter import F
from nornir_utils.plugins.functions import print_result

def file_copy(task):
    # Obtain the group_name
    group_name = task.host.platform

    # Set the filename based on the platform (ios, eos, et cetera)
    source_file = "arista_test999.txt"
    dest_file = f"{group_name}/{task.host.name}-{source_file}"

    # Transfer the file
    results = task.run(
        netmiko_file_transfer,
        source_file=source_file,
        dest_file=dest_file,
        direction="get",
    )

    print()
    print("-" * 40)
    print(task.host)
    print(source_file)
    print()
    if results[0].changed is False:
        print("File not transferred: correct local file already exists")
    else:
        print("File downloaded")

    if results[0].result is True:
        print("Retrieved file exists and is correct")
    print("-" * 40)
    print()


if __name__ == "__main__":

    nr = InitNornir(config_file="config.yaml")
    #nr = nr.filter(name="arista1")
    nr = nr.filter(F(groups__contains="eos"))    
    results = nr.run(task=file_copy)
#    print_result(results)


