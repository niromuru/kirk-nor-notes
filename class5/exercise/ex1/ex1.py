from nornir import InitNornir
from nornir.core.filter import F
from nornir_utils.plugins.functions import print_result
from nornir_napalm.plugins.tasks import napalm_configure



def deploy_snmp(task):
    snmp_string = task.host['snmp_id']
    if task.host.groups[0].name == "ios":
        #import ipdb; ipdb.set_trace()
        cfg = f"snmp-server chassis-id {snmp_string}"
        dry_result = task.run(task=napalm_configure, configuration=cfg, dry_run=True)
    
        if dry_result.failed:
            print("One or more hosts failed during dry-run. Aborting commit.")
            sys.exit(1)


        print_result(dry_result)
        confirm = input("Commit these changes? [y/N]: ").strip().lower()
    
        if confirm not in ("y", "yes"):
            print("Commit cancelled.")
            return


        result = task.run(task=napalm_configure, configuration=cfg, dry_run=False)
        print_result(result)
        #return result

    elif task.host.groups[0].name == "eos":
        #import ipdb; ipdb.set_trace()
        cfg = f"snmp-server chassis-id {snmp_string}-{task.host.name}"
        dry_result = task.run(task=napalm_configure, configuration=cfg, dry_run=True)
    
        if dry_result.failed:
            print("One or more hosts failed during dry-run. Aborting commit.")
            sys.exit(1)

        print_result(dry_result)
        confirm = input("Commit these changes? [y/N]: ").strip().lower()
    
        if confirm not in ("y", "yes"):
            print("Commit cancelled.")
            return
        
        result = task.run(task=napalm_configure, configuration=cfg, dry_run=False)
        print_result(result)
        #return result

def main():
    with InitNornir(config_file="config.yaml", logging={"enabled": False}) as nr:
        nr = nr.filter(F(groups__contains="ios") | F(groups__contains="eos"))
        #nr = nr.filter(F(groups__contains="eos"))
        deploy_result = nr.run(task=deploy_snmp)
        #print_result(deploy_result)


if __name__ == "__main__":
    main()
