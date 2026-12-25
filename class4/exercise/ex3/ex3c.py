from nornir import InitNornir
from nornir_netmiko import netmiko_send_config
from nornir.core.filter import F
from nornir_utils.plugins.functions import print_result
from nornir_netmiko import netmiko_send_command
from nornir.core.task import Result
import sys



def configure_vlan(task, vlan_id, vlan_name):
    changed = False
    # import pdbr
    # pdbr.set_trace()
    #print()
    #print(task.host)

    multi_result = task.run(
        task=netmiko_send_command, command_string=f"show vlan brief | i {vlan_id}"
    )

    # Inspect results and return if already correct
    vlan_out = multi_result[0].result
    if vlan_out:
        existing_vlan_id = vlan_out.split()[0]
        existing_vlan_name = vlan_out.split()[1]
        #import ipdb; ipdb.set_trace()
        if existing_vlan_id == vlan_id and existing_vlan_name == vlan_name:
            task_result = multi_result
            return Result(host=task.host, changed=False, failed=False, result="No changes: configuration already correct.", task_result=task_result)
    else:
        # To force enable mode
        net_connect = task.host.get_connection("netmiko", task.nornir.config)
        #net_connect.enable()   ### entering enable will become a requirement depending on user accout privillage
        #print("gloabal delay factor : ", net_connect.global_delay_factor)
        #print("fast_cli : ", net_connect.fast_cli)

        # Direct inline configsi
        commands = [f"vlan {vlan_id}", f"name {vlan_name}"]
        #commands = ["interface loopback90", "ip address 172.31.90.1/32"]
        task_result = task.run(task=netmiko_send_config, config_commands=commands)
        #print(f"Configurations Applied on {task.host}")
        #print(task_result[0].result)
        return Result(host=task.host, changed=True, failed=False, result=f"Configurations Applied on {task.host}", task_result=task_result)


def main():

    print("Script name:", sys.argv[0])
    print("Arguments:", sys.argv[1:])
    
    no_of_args = len(sys.argv)
    
    print(f"Total arguments: {no_of_args}")
    
    try:
    	if no_of_args != 3:
    		raise ValueError("Incorrect number of arguments")
    
    	vlan_id = sys.argv[1]
    	vlan_name = sys.argv[2]
    
    	print(f"VLAN ID: {vlan_id}")
    	print(f"VLAN Name: {vlan_name}")
    
    except ValueError:
    	print("Error: This script requires two arguments: a VLAN ID followed by its name.")
    	sys.exit(1)
    
    
    commands = [f"vlan {vlan_id}", f"name {vlan_name}"]
    print("printing commands")
    print(commands)
    
    nr = InitNornir(
           config_file="config.yaml", runner={"plugin": "serial", "options": {}}
       )
    nxos_filt = F(groups__contains="nxos")
    eos_filt = F(groups__contains="eos")
    nr = nr.filter(nxos_filt | eos_filt)
    #nr = nr.filter(name="nxos1")
    result = nr.run(task=configure_vlan, vlan_id = vlan_id, vlan_name = vlan_name)
    test = result.items()
    #import ipdb; ipdb.set_trace()
    for k, v in result.items():
        print(k)
        print("-" * 50)
        print("Did the configuration change : ",v[0].changed)
        print("Did the task fail : ", v[0].failed)
        print()
        print(v[0].result)
        print()
        print(v[0].task_result[0].result)
        print()

if __name__ == "__main__":

	main()
