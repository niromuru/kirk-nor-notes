from nornir import InitNornir
from nornir_netmiko import netmiko_send_command
from nornir_utils.plugins.functions import print_result
import sys

def custom_task(task):

    print(task.host)

    #import pdbr; pdbr.set_trace()
    results = task.run(task=netmiko_send_command, command_string="show ip interface" )
    #print_result(results)

    if "syntax error" in results.result:
        raise ValueError("syntax error reported")



# following block doesn't do the job since try block won't raise an error    
#   try:
#       "syntax error" not in results[0].result
#   except  ValueError:
#       print("syntax error reported")
#       #sys.exit(1)
if __name__ == "__main__":

    nr = InitNornir(
        config_file="config.yaml", runner={"plugin": "serial", "options": {}}
    )
    nr = nr.filter(name="srx2")
    agg_result = nr.run(task=custom_task)
    print_result(agg_result)
