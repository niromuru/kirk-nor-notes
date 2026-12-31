from nornir import InitNornir
from nornir_jinja2.plugins.tasks import template_file
from nornir_jinja2.plugins.tasks import template_string  # noqa
from nornir.core.filter import F
from nornir_utils.plugins.functions import print_result
from nornir.core.exceptions import NornirSubTaskError
from nornir.core.task import Result

def my_task(task):
    #import pdbr; pdbr.set_trace()
    try:
        render = task.run(
            task=template_file, template="nxos.j2", path=".", **task.host
        )
    except NornirSubTaskError:
        task.results.pop() 
        msg = "Encountered Jinja2 error"
        return Result(
            changed=False,
            diff=None,
            result=msg,
            host=task.host,
            failed=False,
            exception=None,
        ) 

    #print(render[0].result)


def main():
    #nr = InitNornir(config_file="config.yaml", logging={"enabled": False})
    nr = InitNornir(
        config_file="config.yaml", 
        runner={"plugin": "serial", "options": {}}
    )

    nr = nr.filter(F(groups__contains="nxos"))
    #import pdbr; pdbr.set_trace()

    agg_result = nr.run(task=my_task)
    import pdbr; pdbr.set_trace()
    print_result(agg_result)


if __name__ == "__main__":
    main()

