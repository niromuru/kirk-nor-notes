import napalm.eos  # noqa
import napalm.nxos  # noqa
from nornir import InitNornir
from nornir.core.filter import F
from nornir_utils.plugins.functions import print_result
import sys
from nornir_napalm.plugins.tasks import napalm_get
from nornir_napalm.plugins.tasks import napalm_configure



def configure_vlan(task, vlan_id, vlan_name):

    #import pdbr; pdbr.set_trace()

    # Direct inline configsi
    commands = f"""vlan {vlan_id}
     name {vlan_name}"""

    results = task.run(task=napalm_configure, configuration=commands)
    #import pdbr; pdbr.set_trace()
    print()
    print(task.host)
    print("-" * 50)
    print(f"Configurations Applied on {task.host}")
    #print(results[0].diff)
    print_result(results)


def main():
    #import ipdb; ipdb.set_trace()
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
           #config_file="config.yaml", runner={"plugin": "serial", "options": {}}
           config_file="config.yaml", runner={"plugin": "threaded", "options": {"num_workers" : 10}}
       )
    nxos_filt = F(groups__contains="nxos")
    eos_filt = F(groups__contains="eos")
    nr = nr.filter(eos_filt|nxos_filt)
    #nr = nr.filter(name="nxos1")
    nr.run(task=configure_vlan, vlan_id = vlan_id, vlan_name = vlan_name)


if __name__ == "__main__":

	main()
