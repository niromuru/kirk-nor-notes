from nornir import InitNornir
from nornir_utils.plugins.functions import print_result
from nornir.core.filter import F
from nornir_utils.plugins.tasks.data import load_yaml
from nornir_utils.plugins.tasks.data import load_json  # noqa
from nornir_jinja2.plugins.tasks import template_file
from nornir_jinja2.plugins.tasks import template_string  # noqa

TEMPLATE_STR = """{%- for acl, rules in acls.items() %}
  {%- for entry in rules %}

set firewall family inet filter {{ acl }} term {{ entry['term_name'] }} from protocol {{ entry['protocol'] }}
set firewall family inet filter {{ acl }} term {{ entry['term_name'] }} from destination-port {{ entry['destination_port'] }}
set firewall family inet filter {{ acl }} term {{ entry['term_name'] }} from destination-address {{ entry['destination_address'] }}
set firewall family inet filter {{ acl }} term {{ entry['term_name'] }} then {{ entry['state'] }}
  {%- endfor %}
{%- endfor %}"""  # noqa

def load_data(task):
    #injson = task.run(task=load_json, file=f"junos/{task.host.name}.json")
    #print(injson[0].result)
    inyaml = task.run(task=load_yaml, file=f"junos/{task.host.name}.yaml")
    #print_result(inyaml)
    #print_result(inyaml[0].result)
    #import ipdb; ipdb.set_trace()
    #entries = inyaml[0].result['my_acl']
    acl = inyaml[0].result
    
    print(acl) 

    multi_result = task.run(task=template_string, template=TEMPLATE_STR, acls=acl)
    print(multi_result[0].result)



def main():
    nr = InitNornir(config_file="config.yaml", logging={"enabled": False})
    nr = nr.filter(F(groups__contains="junos"))
    result = nr.run(task=load_data)
    #print_result(result)


if __name__ == "__main__":
    main()

