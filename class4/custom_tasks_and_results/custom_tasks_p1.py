from nornir import InitNornir


def my_task(task, my_str):
    print(task.host)
    #print(task.group)
    #import pdbr
    #pdbr.set_trace()
    print(f"{my_str} Hello, World!")


def main():
    nr = InitNornir(
        config_file="config.yaml",
        logging={"enabled": False},
        runner={"plugin": "serial", "options": {}},
    )
    nr = nr.filter(name="arista1")
    nr.run(task=my_task, my_str="Hey")


if __name__ == "__main__":
    main()
