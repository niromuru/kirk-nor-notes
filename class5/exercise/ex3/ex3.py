from nornir import InitNornir
from nornir_utils.plugins.functions import print_result
from nornir.core.filter import F
from nornir_utils.plugins.tasks.data import load_yaml
from nornir_utils.plugins.tasks.data import load_json  # noqa


def load_data(task):
    #injson = task.run(task=load_json, file=f"junos/{task.host.name}.json")
    #print(injson[0].result)
    inyaml = task.run(task=load_yaml, file=f"junos/{task.host.name}.yaml")
    #print_result(inyaml)
    #print_result(inyaml[0].result)
    #import ipdb; ipdb.set_trace()
    entries = inyaml[0].result['my_acl']
    my_acl = ("")
    for item in entries:
        s1 = f"set firewall family inet filter my_acl term {item['term_name']} from protocol {item['protocol']}\n"
        s2 = f"set firewall family inet filter my_acl term {item['term_name']} from destination-port {item['destination_port']}\n"
        s3 = f"set firewall family inet filter my_acl term {item['term_name']} from destination-address {item['destination_address']}\n"
        s4 = f"set firewall family inet filter my_acl term {item['term_name']} then {item['state']}\n"
        acl_rule = s1 + s2 + s3 + s4
        my_acl = my_acl + acl_rule
        #print(acl_rule) 
    
    print(my_acl) 


def main():
    nr = InitNornir(config_file="config.yaml", logging={"enabled": False})
    nr = nr.filter(F(groups__contains="junos"))
    result = nr.run(task=load_data)
    #print_result(result)


if __name__ == "__main__":
    main()

