from nornir import InitNornir
from nornir.core.filter import F
from nornir_netmiko import netmiko_send_command
from pprint import pprint
import ipdb


nr = InitNornir(config_file="config.yaml")
#eos = F(groups__contains = "eos")
#AGG = F(role="AGG")
#WAN_filt = F(role="WAN")
#wifi_filt = F(site_details__wifi_password__contains="racecar")
#nr = nr.filter(WAN_filt & wifi_filt)


def eos_filter(inventory):

    eos = F(groups__contains = "eos")
    nr = inventory.filter(eos)

    #ipdb.set_trace()
    result = nr.run(task=netmiko_send_command, command_string="show interface status", use_textfsm=True)

    pprint(result)
    for k,v in result.items():
        print()
        print(k)
        print(v[0].result)


def eos_data(inventory):

    eos = F(groups__contains = "eos")
    nr = inventory.filter(eos)

    #ipdb.set_trace()
    result = nr.run(task=netmiko_send_command, command_string="show interface status", use_textfsm=True)

    pprint(result)
    print()
    switch_table = {}
    for switch,data in result.items():
        switch_table[switch] = {}
        for d in data[0].result:
            #ipdb.set_trace()
            intf_name = d['port']
            port_details = {}
            port_details['status'] = d['status']
            port_details['vlan'] = d['vlan_id']
            switch_table[switch][intf_name] = port_details
    pprint(switch_table)
#print(nr.inventory.hosts)
#print()
#print()
#
#print()
#print()
#print(nr.inventory.hosts['arista3'].items())


if __name__ == "__main__":
    #eos_filter(nr)
    print("=" * 75)
    print()
    eos_data(nr)
