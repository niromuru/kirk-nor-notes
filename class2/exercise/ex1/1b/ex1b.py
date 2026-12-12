from nornir import InitNornir

def main():
    nr = InitNornir(config_file="config.yaml")
    worker = nr.config.runner.options
    #import ipdb; ipdb.set_trace()
    if worker == {}:
        worker = 20
        print(f"Number of workers is {worker}")
    else:
        print(f"Number of workers is {worker['num_workers']}!")

if __name__ == "__main__":
    main()
