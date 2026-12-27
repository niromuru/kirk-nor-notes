from nornir import InitNornir
from nornir_jinja2.plugins.tasks import template_file
from nornir_jinja2.plugins.tasks import template_string  # noqa


TEMPLATE_STR = """interface loopback{{ int_num }}
  description {{ descr | reverse }}
  no shut"""




def main():
    nr = InitNornir(config_file="config.yaml", logging={"enabled": False})
    nr = nr.filter(name="srx2")
    # import pdbr; pdbr.set_trace()
    result = nr.run(task=template_string, template=TEMPLATE_STR, int_num="1234", descr="loopy")

    print(result['srx2'][0].result)


if __name__ == "__main__":
    main()

