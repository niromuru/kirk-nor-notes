from nornir import InitNornir
from nornir.core.filter import F
from nornir_utils.plugins.functions import print_result
from nornir_napalm.plugins.tasks import napalm_configure
from nornir_napalm.plugins.tasks import napalm_get


def get_config(task):
    #import ipdb; ipdb.set_trace()
    result = task.run(task=napalm_get, getters=["config"])    
    print_result(result)
    #return result

def main():
    with InitNornir(config_file="config.yaml", logging={"enabled": False}) as nr:
        nr = nr.filter(F(groups__contains="eos"))
        #import ipdb; ipdb.set_trace()

        #for name, host in nr.inventory.hosts.items():
        #    params = host.get_connection_parameters("netmiko")
        #    extras = params.extras or {}

        #    print(name)
        #    print("  port:       ", params.port)
        #    print("  platform:   ", params.platform)
        #    print("  device_type:", extras.get("device_type"))
        #    print("  delay:      ", extras.get("global_delay_factor"))

        for name, host in nr.inventory.hosts.items():
            napalm = host.get_connection_parameters("napalm")
            #netmiko = host.get_connection_parameters("netmiko")

            print(name)
            print("  napalm platform: ", napalm.platform)           # eos
            print("  napalm port:     ", napalm.port) # 443
            #print("  netmiko platform:", netmiko.platform)          # arista_eos
            #print("  netmiko delay:   ", (netmiko.extras or {}).get("global_delay_factor"))  # 1

        config_result = nr.run(task=get_config)
        #print_result(config_result)



if __name__ == "__main__":
    main()
