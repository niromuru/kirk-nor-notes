from nornir import InitNornir

def main():
    nr = InitNornir(config_file="config.yaml", runner={"plugin": "threaded", "options": {"num_workers": 15}})
    worker = nr.config.runner.options
    if worker == {}:
        worker = 20
        print(f"Number of workers is {worker}")
    else:
        print(f"Number of workers is {worker['num_workers']}!")

if __name__ == "__main__":
    main()
