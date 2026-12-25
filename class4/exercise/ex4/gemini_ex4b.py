import argparse
import sys

# import napalm modules to avoid current locking issue with imports in NAPALM
import napalm.eos  # noqa
import napalm.nxos  # noqa

from nornir import InitNornir
from nornir.core.filter import F
from nornir_napalm.plugins.tasks import napalm_configure
from nornir_utils.plugins.functions import print_result


def configure_vlan(task, vlan_id, vlan_name, dry_run):
    config_string = f"vlan {vlan_id}\n  name {vlan_name}"
    task.run(
        task=napalm_configure,
        configuration=config_string,
        dry_run=dry_run,
    )


def parse_args():
    parser = argparse.ArgumentParser(
        description="Configure a VLAN on EOS/NX-OS hosts via Nornir + NAPALM."
    )
    parser.add_argument("vlan_id", help="VLAN ID (e.g., 32)")
    parser.add_argument("vlan_name", help="VLAN name (e.g., snmp32)")
    parser.add_argument(
        "--config",
        default="config.yaml",
        help="Path to Nornir config file (default: config.yaml)",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    nr = InitNornir(config_file=args.config)
    target_nr = nr.filter(F(groups__contains="eos") | F(groups__contains="nxos"))

    if not target_nr.inventory.hosts:
        print("No hosts matched eos/nxos groups.")
        sys.exit(1)

    print(f"--- Dry run: VLAN {args.vlan_id} ({args.vlan_name}) ---")
    dry_result = target_nr.run(
        task=configure_vlan,
        vlan_id=args.vlan_id,
        vlan_name=args.vlan_name,
        dry_run=True,
    )
    print_result(dry_result, vars=["diff"])

    if dry_result.failed:
        print("One or more hosts failed during dry-run. Aborting commit.")
        sys.exit(1)

    confirm = input("Commit these changes? [y/N]: ").strip().lower()
    if confirm not in ("y", "yes"):
        print("Commit cancelled.")
        return

    print(f"--- Committing: VLAN {args.vlan_id} ({args.vlan_name}) ---")
    commit_result = target_nr.run(
        task=configure_vlan,
        vlan_id=args.vlan_id,
        vlan_name=args.vlan_name,
        dry_run=False,
    )
    print_result(commit_result, vars=["diff"])


if __name__ == "__main__":
    main()
