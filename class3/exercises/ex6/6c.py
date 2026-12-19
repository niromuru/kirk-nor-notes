import pdbr # noqa
from rich import print
from nornir import InitNornir
from nornir_napalm.plugins.tasks import napalm_get
from nornir_utils.plugins.functions import print_result
from nornir.core.filter import F

def main():
    nr = InitNornir(config_file="config.yaml")
    nxos_filt = F(groups__contains="nxos")
    nr = nr.filter(nxos_filt)
    #my_results = nr.run(task=napalm_get, getters=["config"], retrieve= "running")
    #print_result(my_results)
    my_results = nr.run(
        task=napalm_get,
        getters=["config", "facts"],
        getters_options={"config": {"retrieve": "running"}},
    )
    print_result(my_results)


if __name__ == "__main__":
    main()
