
(py3_venv) [niroshen@norn19a netmiko_direct_task]$ cd ..
(py3_venv) [niroshen@norn19a bonus1]$ ls
ansible_inventory  napalm_direct_task  netmiko_direct_task  netmiko_napalm     netmiko_ssh_keys   netmiko_telnet
my_terminal_logs   napalm_nxos_ssh     netmiko_multiline    netmiko_prompting  netmiko_ssh_proxy  transform_function
(py3_venv) [niroshen@norn19a bonus1]$ ls -ltr
total 0
drwxr-xr-x. 2 niroshen niroshen  53 Jan  1 23:17 netmiko_prompting
drwxr-xr-x. 2 niroshen niroshen  98 Jan  1 23:17 netmiko_napalm
drwxr-xr-x. 2 niroshen niroshen  74 Jan  1 23:17 netmiko_multiline
drwxr-xr-x. 2 niroshen niroshen  66 Jan  1 23:17 napalm_nxos_ssh
drwxr-xr-x. 2 niroshen niroshen  83 Jan  1 23:17 napalm_direct_task
drwxr-xr-x. 2 niroshen niroshen  68 Jan  1 23:17 netmiko_telnet
drwxr-xr-x. 2 niroshen niroshen  68 Jan  1 23:17 netmiko_ssh_proxy
drwxr-xr-x. 2 niroshen niroshen 110 Jan  1 23:17 netmiko_ssh_keys
drwxr-xr-x. 4 niroshen niroshen  35 Jan  1 23:17 transform_function
drwxr-xr-x. 3 niroshen niroshen 122 Jan  2 01:12 ansible_inventory
drwxr-xr-x. 2 niroshen niroshen  50 Jan  2 02:36 netmiko_direct_task
drwxr-xr-x. 2 niroshen niroshen  93 Jan  2 02:42 my_terminal_logs
(py3_venv) [niroshen@norn19a bonus1]$ cd netmiko_prompting
(py3_venv) [niroshen@norn19a netmiko_prompting]$
(py3_venv) [niroshen@norn19a netmiko_prompting]$
(py3_venv) [niroshen@norn19a netmiko_prompting]$ ls
config.yaml  netmiko_prompting.py
(py3_venv) [niroshen@norn19a netmiko_prompting]$ cat config.yaml
logging:
  enabled: False

inventory:
  plugin: SimpleInventory
  options:
    host_file: "~/nornir_inventory/hosts.yaml"
    group_file: "~/nornir_inventory/groups.yaml"
    defaults_file: "~/nornir_inventory/defaults.yaml"

runner:
  plugin: serial
(py3_venv) [niroshen@norn19a netmiko_prompting]$
(py3_venv) [niroshen@norn19a netmiko_prompting]$
(py3_venv) [niroshen@norn19a netmiko_prompting]$
(py3_venv) [niroshen@norn19a netmiko_prompting]$ cat netmiko_prompting.py
import pdbr  # noqa
from nornir import InitNornir


def netmiko_prompting(task):
    """
    Some commands prompt for confirmation:

    cisco4#del flash:/test_file1.txt
    Delete filename [test_file1.txt]?
    Delete bootflash:/test_file1.txt? [confirm]y
    """

    # Manually create Netmiko connection
    net_connect = task.host.get_connection("netmiko", task.nornir.config)

    filename = "exercise1.txt"
    del_cmd = f"del flash:/{filename}"

    cmd_list = [del_cmd, "\n", "y"]
    output = ""

    # pdbr.set_trace()
    for cmd in cmd_list:
        # Use timing mode
        output += net_connect.send_command_timing(
            cmd, strip_prompt=False, strip_command=False
        )

    print()
    print("#" * 80)
    print(task.host.name)
    print("---")
    print(output)
    print("#" * 80)
    print()


if __name__ == "__main__":
    # Use a context-manager so connections are gracefully closed
    with InitNornir(config_file="config.yaml") as nr:
        cisco4_nr = nr.filter(name="cisco4")
        cisco4_nr.run(task=netmiko_prompting)
(py3_venv) [niroshen@norn19a netmiko_prompting]$
(py3_venv) [niroshen@norn19a netmiko_prompting]$
(py3_venv) [niroshen@norn19a netmiko_prompting]$ history | grep netmiko
  444  history | grep netmiko
  445  netmiko-show --cmd "show ip bgp sum" nxos
  463  vi failed_netmiko.py
  464  python failed_netmiko.py
  516  vi test_netmiko_pdb.py
  522  python test_netmiko_pdb.py
  523  cat test_netmiko_pdb.py
  524  vi test_netmiko_pdb.py
  525  vi test_netmiko_slog1.py
  527  ls test_netmiko_slog1.py
  530  python test_netmiko_slog1.py
  533  vi test_netmiko_slog1.py
  535  python test_netmiko_slog1.py
  540  vi test_netmiko_slog2.py
  542  cat test_netmiko_slog2.py
  543  python test_netmiko_slog2.py
  617  cp /home/niroshen/kirk-nor-notes/class4/netmiko_config/config.yaml  .
  926  #### imported nornir and netmiko exceptions
  999  cat failed_netmiko.py
 1089  cd netmiko_direct_task/
 1092  cat netmiko_direct.py
 1093  python netmiko_direct.py
 1094  vi netmiko_direct.py
 1095  cat netmiko_direct.py
 1096  python netmiko_direct.py
 1097  vi netmiko_direct.py
 1098  python netmiko_direct.py
 1099  vi netmiko_direct.py
 1100  cat netmiko_direct.py
 1101  python netmiko_direct.py
 1102  vi ../../my_terminal_logs/netmiko_direct_task.py
 1103  vi ../my_terminal_logs/netmiko_direct_task.py
 1108  cd netmiko_prompting
 1111  cat netmiko_prompting.py
 1112  history | grep netmiko
(py3_venv) [niroshen@norn19a netmiko_prompting]$ history | grep netmiko-send
 1113  history | grep netmiko-send
(py3_venv) [niroshen@norn19a netmiko_prompting]$ netmiko-show --cmd "dir" cisco

╭─ cisco3 ──────────────────────────────────────────────────────────────────────────────────────────╮
│                                                                                                   │
│ Directory of bootflash:/                                                                          │
│                                                                                                   │
│    11  drwx            16384  May 28 2018 11:14:59 -07:00  lost+found                             │
│ 32641  drwx             4096  May 13 2026 15:33:14 -07:00  .prst_sync                             │
│    12  -rw-        427968764  May 28 2018 11:26:42 -07:00  c1100-universalk9_ias.16.08.01.SPA.bin │
│ 73441  drwx             4096  May 13 2026 15:32:09 -07:00  .installer                             │
│ 48961  drwx             4096  Dec 11 2023 18:10:30 -08:00  core                                   │
│ 40801  drwx             4096  May 28 2018 11:31:22 -07:00  .rollback_timer                        │
│ 65281  drwx            90112   Jan 2 2027 02:39:18 -08:00  tracelogs                              │
│    13  -rw-               30  May 13 2026 15:33:15 -07:00  throughput_monitor_params              │
│ 122401  drwx             4096  May 28 2018 11:32:46 -07:00  onep                                  │
│    14  -rw-               34   Oct 1 2018 13:41:53 -07:00  pnp-tech-time                          │
│    15  -rw-            58279   Oct 1 2018 13:42:05 -07:00  pnp-tech-discovery-summary             │
│    16  -rw-             1916  Feb 10 2025 13:39:22 -08:00  vlan.dat                               │
│    17  -rw-            10789  Dec 28 2026 04:15:42 -08:00  candidate_config.txt                   │
│    18  -rw-            10984  Dec 28 2026 04:15:44 -08:00  rollback_config.txt                    │
│   139  -rw-               10   Jun 7 2025 15:08:58 -07:00  yes                                    │
│ 155041  drwx             4096  Sep 15 2022 02:43:51 -07:00  y                                     │
│ 89761  drwx             4096  Feb 19 2019 20:18:33 -08:00  no                                     │
│    56  -rw-               24   Jun 3 2022 10:33:20 -07:00  ios_test.txt                           │
│    63  -rw-                8  Feb 11 2021 14:33:04 -08:00  alTestv1.txt                           │
│    19  -rw-             4519  May 15 2020 04:15:39 -07:00  cisco3-cfg-May-15-11-15-39.580-111     │
│    21  -rw-             4747   Oct 5 2019 10:47:56 -07:00  cisco3-cfg-Oct--5-17-47-56.343-0       │
│    24  -rw-            10958  Aug 15 2023 20:36:27 -07:00  running-config                         │
│    31  -rw-             4747   Oct 5 2019 10:51:49 -07:00  cisco3-cfg-Oct--5-17-51-49.660-1       │
│    28  -rw-               19  Sep 21 2026 12:22:22 -07:00  test9.txt                              │
│    65  -rw-               50   Feb 3 2025 14:06:15 -08:00  test-ktb.txt                           │
│   110  -rw-               42  Dec 16 2022 01:23:11 -08:00  \n                                     │
│    33  -rw-             4747   Oct 5 2019 10:54:26 -07:00  cisco3-cfg-Oct--5-17-54-26.295-2       │
│    32  -rw-               10  Feb 15 2023 10:46:48 -08:00  test_file1.txt                         │
│    47  -rw-               98   Mar 9 2021 16:03:40 -08:00  mergeTest.txt                          │
│    30  -rw-             4224  Apr 25 2019 04:15:42 -07:00  cisco3-cfg-Apr-25-11-15-42.139-54      │
│    20  -rw-             4127  Apr 26 2019 04:15:44 -07:00  cisco3-cfg-Apr-26-11-15-44.638-55      │
│    26  -rw-             4096  Apr 29 2019 04:15:46 -07:00  cisco3-cfg-Apr-29-11-15-46.198-57      │
│    95  -rw-             2214   Jul 9 2024 05:13:57 -07:00  100_test.py                            │
│    61  -rw-               35  Jun 22 2023 11:17:16 -07:00  arista_test.txt                        │
│    42  -rw-            10695  Feb 22 2021 19:34:10 -08:00  show_ip_int_brief.txt                  │
│    41  -rw-           104178  Dec 30 2020 06:47:05 -08:00  'Line                                  │
│ 146882  drwx             4096  Sep 15 2022 02:42:35 -07:00  test3.txt                             │
│    22  -rw-             4127  Apr 27 2019 04:15:45 -07:00  cisco3-cfg-Apr-27-11-15-45.453-56      │
│    37  -rw-             4748   Oct 5 2019 11:00:43 -07:00  cisco3-cfg-Oct--5-18-00-43.783-4       │
│    38  -rw-             4547   Oct 5 2019 11:02:39 -07:00  cisco3-cfg-Oct--5-18-02-39.566-5       │
│    39  -rw-             4748   Oct 5 2019 11:04:07 -07:00  cisco3-cfg-Oct--5-18-04-07.058-6       │
│    40  -rw-             4748   Oct 6 2019 00:38:46 -07:00  cisco3-cfg-Oct--6-07-38-46.190-7       │
│    94  -rw-              124  Jul 29 2023 19:06:23 -07:00  new_dns.txt                            │
│    97  -rw-               76  Jul 24 2021 10:05:43 -07:00  cfg.txt                                │
│    44  -rw-             4748   Oct 6 2019 00:57:52 -07:00  cisco3-cfg-Oct--6-07-57-52.174-8       │
│    45  -rw-             4748   Oct 6 2019 04:15:48 -07:00  cisco3-cfg-Oct--6-11-15-48.317-9       │
│    29  -rw-              124  Apr 24 2023 17:28:24 -07:00  config_changes.txt                     │
│    35  -rw-               10  Jul 19 2023 03:27:07 -07:00  test_file1_new.txt                     │
│   124  -rw-               17   Mar 5 2024 10:13:59 -08:00  tima.txt                               │
│    62  -rw-               25  Jun 23 2023 19:59:08 -07:00  iosvlan.txt                            │
│    48  -rw-             4897   Oct 7 2019 10:59:50 -07:00  cisco3-cfg-Oct--7-17-59-50.048-0       │
│    49  -rw-             4897   Oct 7 2019 11:03:38 -07:00  cisco3-cfg-Oct--7-18-03-38.232-0       │
│    50  -rw-             4896   Oct 7 2019 11:07:48 -07:00  cisco3-cfg-Oct--7-18-07-48.591-0       │
│    23  -rw-             4384   Oct 7 2019 11:47:19 -07:00  cisco3-cfg-Oct--7-18-47-19.352-0       │
│    46  -rw-               33  Dec 28 2026 03:33:22 -08:00  merge_config.txt                       │
│ 163201  drwx             4096  Sep 15 2022 02:45:16 -07:00  test4.txt                             │
│    87  -rw-               25  Jun 23 2023 22:55:35 -07:00  flash:                                 │
│    43  -rw-             9542  Jul 30 2023 06:17:01 -07:00  show_interfaces_jjs.txt                │
│    54  -rw-                9  Jun 28 2023 12:43:46 -07:00  test_file.txt                          │
│    74  -rw-               21  Nov 22 2022 06:24:38 -08:00  aa_sea.txt                             │
│    59  -rw-        542086804  May 19 2020 17:10:59 -07:00  c1100-universalk9_ias.16.12.03.SPA.bin │
│    89  -rw-               10  Jul 10 2023 00:35:48 -07:00  test-mc.txt                            │
│    91  -rw-               10   Jul 9 2023 11:14:05 -07:00  test-js.txt                            │
│    53  -rw-             4482  May 10 2020 04:15:36 -07:00  cisco3-cfg-May-10-11-15-35.747-108     │
│    57  -rw-             4452  May 11 2020 04:15:36 -07:00  cisco3-cfg-May-11-11-15-36.522-109     │
│    73  -rw-            12728  Mar 21 2021 04:00:36 -07:00  show_intf_jg.txt                       │
│    75  -rw-              124  Sep 10 2024 11:16:34 -07:00  cfg_name_servers.txt                   │
│    52  -rw-              124  Oct 13 2021 04:40:57 -07:00  config.txt                             │
│    58  -rw-               10   Apr 9 2023 04:54:01 -07:00  test-pdb.txt                           │
│    70  -rw-               77  May 26 2022 19:34:11 -07:00  tonyzhang_test2.txt                    │
│    64  -rw-            10894  Oct 15 2020 15:15:29 -07:00  myfilecrap6.txt                        │
│    55  -rw-             9561  Mar 22 2024 13:19:49 -07:00  show_interfaces_ta.txt                 │
│    72  -rw-               17   Dec 7 2020 16:44:31 -08:00  tim5.txt                               │
│    67  -rw-               10  Apr 22 2023 15:50:49 -07:00  test-mlt.txt                           │
│ 138721  drwx             4096  May 21 2020 14:57:23 -07:00  gs_script                             │
│    68  -rw-           132108  May 13 2026 15:32:53 -07:00  memleak.tcl                            │
│ 97921  drwx             4096  May 21 2020 15:02:55 -07:00  virtual-instance                       │
│ 106081  drwx             4096  May 21 2020 16:13:18 -07:00  .dbpersist                            │
│ 114241  drwx             4096  May 13 2026 15:33:25 -07:00  license_evlog                         │
│    80  -rw-               10  Apr 22 2023 15:51:05 -07:00  test-mlt1.txt                          │
│    36  -rw-            10695  Mar 21 2021 03:43:15 -07:00  show_interfaces1.txt                   │
│    76  -rw-              125  Mar 21 2021 09:08:44 -07:00  cfg_name_servers_mf.txt                │
│    25  -rw-               42  Apr 28 2025 08:01:36 -07:00  test2.txt                              │
│    93  -rw-               10  Oct 12 2023 15:40:21 -07:00  test-rtp.txt                           │
│    51  -rw-              124  Mar 23 2021 07:51:18 -07:00  lesson9_config.txt                     │
│   130  -rw-               24  Nov 29 2021 18:01:16 -08:00  a.txt                                  │
│    83  -rw-             9558  Apr 24 2023 17:30:17 -07:00  show_interfaces_pdb.txt                │
│    34  -rw-             9574  Jul 12 2021 08:25:08 -07:00  kdfw_show_interfaces.txt               │
│    98  -rw-              730  Mar 27 2021 02:56:20 -07:00  show_ip_int_brief_mf.txt               │
│    77  -rw-            10695  Feb 22 2021 19:34:01 -08:00  show_ip_int_brief.tx                   │
│    78  -rw-            10696  Mar 22 2021 04:58:03 -07:00  show_interfaces.txt                    │
│    79  -rw-             9580   Feb 3 2025 14:11:50 -08:00  show_interfaces_ktb.txt                │
│    66  -rw-               10  Jul 19 2023 03:35:13 -07:00  test_file2_new.txt                     │
│    82  -rw-               77  May 26 2022 19:34:22 -07:00  tonyzhang_test3.txt                    │
│    60  -rw-            11126  Dec 13 2026 04:15:43 -08:00  cisco3-cfg-Dec-13-12-15-43.124-1615    │
│    27  -rw-               19  Feb 15 2025 11:09:41 -08:00  test-mp-1.txt                          │
│   147  -rw-               50  Feb 22 2025 12:46:26 -08:00  test-mrm.txt                           │
│   120  -rw-              124   Apr 2 2021 03:02:08 -07:00  jall-config                            │
│    86  -rw-              123  Aug 15 2023 20:17:26 -07:00  config_1.txt                           │
│   100  -rw-              124  Jun 30 2021 11:45:44 -07:00  name_svrs.txt                          │
│   118  -rw-            10958  Aug 15 2023 20:35:19 -07:00  config_back.txt                        │
│   113  -rw-               17   Mar 5 2024 10:08:31 -08:00  test6.txt                              │
│    96  -rw-              730   Apr 4 2021 04:47:55 -07:00  jall_show_ip_int_brief.txt             │
│    90  -rw-              124  Jul 13 2021 02:45:09 -07:00  config2.cfg                            │
│    92  -rw-               66  Nov 28 2021 20:41:40 -08:00  my_changes.txt                         │
│    69  -rw-               10   Jul 9 2025 21:28:37 -07:00  delete_me.txt                          │
│   136  -rw-               31   Nov 2 2025 14:06:43 -08:00  mytesttxt.txt                          │
│   101  -rw-            10696  Mar 22 2021 08:44:32 -07:00  show_interfaces_aa.txt                 │
│   132  -rw-              326  Jul 12 2024 22:25:15 -07:00  test01.py                              │
│   103  -rw-            10690  Mar 22 2021 08:05:04 -07:00  show_interfaces_ac.txt                 │
│   135  -rw-               20   Jun 8 2025 17:28:48 -07:00  testx.txt                              │
│    99  -rw-              123  Nov 10 2021 20:11:51 -08:00  change_nameservers.txt                 │
│   106  -rw-              649  Jul 30 2023 16:24:04 -07:00  sh_ip_int_brief_jjs.txt                │
│   102  -rw-             9564  Jun 30 2021 11:50:18 -07:00  show_interfaces_bdp.txt                │
│   105  -rw-              124   Jul 1 2021 22:33:37 -07:00  db_name-server_change.txt              │
│   109  -rw-              124  Mar 23 2021 09:18:19 -07:00  reubens_lesson9_2_config.txt           │
│   108  -rw-            10690  Mar 23 2021 10:26:13 -07:00  reubens_lesson9_exe2_config.txt        │
│   111  -rw-            10696  Mar 23 2021 15:38:57 -07:00  roe_showints.txt                       │
│   112  -rw-            10696  Mar 23 2021 11:36:03 -07:00  roe_showinterfaces.txt                 │
│   125  -rw-                0   Sep 3 2021 11:33:57 -07:00  v0.1.0.tar.gz                          │
│   114  -rw-            10690  Mar 23 2021 13:31:29 -07:00  show_interfaces_ds.txt                 │
│   115  -rw-            10696  Mar 23 2021 19:56:09 -07:00  roe_show_interfaces.txt                │
│   134  -rw-               50  Dec 14 2024 06:48:03 -08:00  newfile.txt                            │
│   117  -rw-            10696  Mar 23 2021 21:26:26 -07:00  SphynxInterfaces.txt                   │
│   104  -rw-             9570  Oct 14 2021 16:48:26 -07:00  hv_show_interfaces.txt                 │
│   119  -rw-              124   Apr 2 2021 02:41:03 -07:00  jall_ns_config.txt                     │
│    81  -rw-                9  Sep 11 2024 05:06:56 -07:00  test_file1_gfior.txt                   │
│   140  -rw-               50  Dec 14 2024 07:31:09 -08:00  test-k.txt                             │
│   107  -rw-               77  Jan 26 2022 07:45:59 -08:00  mysession.txt                          │
│   145  -rw-              118   Feb 9 2022 22:31:57 -08:00  prac_loopbacks.txt                     │
│   121  -rw-             9568   Jul 8 2021 10:34:17 -07:00  show_interfaces_jd.txt                 │
│   126  -rw-              124   Jul 9 2021 09:45:44 -07:00  kdfw_cfg_cmds.txt                      │
│    84  -rw-             2214  Dec 12 2024 13:12:05 -08:00  cisco_file.txt                         │
│   127  -rw-               50   Oct 6 2023 09:25:01 -07:00  test-jdlt.txt                          │
│   116  -rw-             9566  Dec 29 2021 05:10:12 -08:00  show_interfaces_adem.txt               │
│    88  -rw-            11126  Dec 15 2026 04:15:44 -08:00  cisco3-cfg-Dec-15-12-15-43.909-1617    │
│    85  -rw-              125  Oct 25 2023 09:08:50 -07:00  dns-servers.txt                        │
│   128  -rw-            11126  Dec 15 2026 15:15:28 -08:00  cisco3-cfg-Dec-15-23-15-27.990-1619    │
│   123  -rw-                9   Sep 9 2024 02:06:51 -07:00  test_file30.txt                        │
│   150  -rw-                2   Jun 8 2025 16:45:59 -07:00  collated_log_20250608-164559           │
│   131  -rw-             4748  Sep 26 2024 21:05:32 -07:00  cisco3-cfg-Oct--5-18-00-43.783-4a      │
│   122  -rw-              649  Aug 16 2023 02:00:57 -07:00  show_ip_int_brief_08_16_2023.txt       │
│   129  -rw-            11229   Oct 1 2025 17:32:29 -07:00  cisco3-cfg-Oct--1-11-15-45.893-1162    │
│   143  -rw-              124  Dec 28 2024 07:43:54 -08:00  cfg_name_servers_dc.txt                │
│    71  -rw-           492064   May 5 2022 17:04:49 -07:00  crashinfo_RP_00_00_20220505-170432-PDT │
│   133  -rw-            11126  Dec 15 2026 15:25:52 -08:00  cisco3-cfg-Dec-15-23-25-52.694-1620    │
│   137  -rw-               10  Dec 19 2026 23:49:24 -08:00  test_file4.txt                         │
│   141  -rw-            10984  Dec 28 2026 04:15:45 -08:00  cisco3-cfg-Dec-28-12-15-45.025-1622    │
│   138  -rw-            11126  Dec 14 2026 04:15:42 -08:00  cisco3-cfg-Dec-14-12-15-42.368-1616    │
│   144  -rw-            11126  Dec 15 2026 15:07:57 -08:00  cisco3-cfg-Dec-15-23-07-57.463-1618    │
│   151  -rw-              592   Jun 8 2025 16:45:59 -07:00  btdecode_err                           │
│   146  -rw-            11126  Dec 11 2026 04:15:42 -08:00  cisco3-cfg-Dec-11-12-15-42.441-1613    │
│   148  -rw-            11126  Dec 12 2026 04:15:43 -08:00  cisco3-cfg-Dec-12-12-15-43.082-1614    │
│   149  -rw-            11090  Dec 27 2026 04:15:42 -08:00  cisco3-cfg-Dec-27-12-15-41.996-1621    │
│                                                                                                   │
│ 2908606464 bytes total (1748033536 bytes free)                                                    │
│                                                                                                   │
╰───────────────────────────────────────────────────────────────────────────────────────────────────╯


╭─ cisco4 ──────────────────────────────────────────────────────────────────────────────────────────╮
│                                                                                                   │
│ Directory of bootflash:/                                                                          │
│                                                                                                   │
│    11  drwx            16384  Aug 17 2018 17:40:38 -07:00  lost+found                             │
│ 48865  drwx             4096  May 30 2024 13:42:22 -07:00  .installer                             │
│ 40721  drwx             4096  Aug 17 2018 17:43:13 -07:00  core                                   │
│ 146593  drwx             4096  May 30 2024 13:43:29 -07:00  .prst_sync                            │
│ 162881  drwx             4096  Aug 17 2018 17:41:50 -07:00  .rollback_timer                       │
│ 81441  drwx            20480   Jan 2 2027 02:35:05 -08:00  tracelogs                              │
│    12  -rw-               30  May 30 2024 13:43:30 -07:00  throughput_monitor_params              │
│ 57009  drwx             4096  Aug 17 2018 17:43:10 -07:00  onep                                   │
│    13  -rw-               34   Oct 1 2018 15:45:15 -07:00  pnp-tech-time                          │
│    14  -rw-            47062   Oct 1 2018 15:45:26 -07:00  pnp-tech-discovery-summary             │
│    15  -rw-        427968764  Aug 17 2018 17:58:49 -07:00  c1100-universalk9_ias.16.08.01.SPA.bin │
│    16  -rw-             7103  Dec 28 2026 04:15:41 -08:00  candidate_config.txt                   │
│    17  -rw-               33  Dec 28 2026 03:33:38 -08:00  merge_config.txt                       │
│    18  -rw-             7253  Dec 28 2026 04:15:43 -08:00  rollback_config.txt                    │
│    20  -rw-             2548  May 17 2019 07:49:22 -07:00  mylog.log                              │
│ 114017  drwx             4096  May 29 2020 09:53:30 -07:00  gs_script                             │
│    22  -rw-           132108  May 30 2024 13:43:08 -07:00  memleak.tcl                            │
│    24  -rw-             4488  May 16 2020 04:15:40 -07:00  cisco4-cfg-May-16-11-15-39.954-125     │
│    25  -rw-             4483  May 17 2020 04:15:38 -07:00  cisco4-cfg-May-17-11-15-38.260-126     │
│    23  -rw-             3296   Apr 1 2024 09:53:20 -07:00  vlan.dat                               │
│    45  -rw-              124  Jun 30 2021 11:47:01 -07:00  name_svrs.txt                          │
│    27  -rw-             4464  May 19 2020 04:15:35 -07:00  cisco4-cfg-May-19-11-15-34.998-128     │
│    28  -rw-        542086804  May 20 2020 11:24:35 -07:00  c1100-universalk9_ias.16.12.03.SPA.bin │
│    31  -rw-             4516  May 22 2020 04:15:36 -07:00  cisco4-cfg-May-22-11-15-35.812-130     │
│    26  -rw-               22  Dec 18 2022 22:17:46 -08:00  test_file.txt                          │
│    29  -rw-             4463  May 18 2020 04:15:37 -07:00  cisco4-cfg-May-18-11-15-36.998-127     │
│    21  -rw-             4564  May 29 2020 04:15:41 -07:00  cisco4-cfg-May-29-11-15-41.526-134     │
│ 65153  drwx             4096  May 29 2020 09:59:03 -07:00  virtual-instance                       │
│    30  -rw-             4552  May 21 2020 04:15:40 -07:00  cisco4-cfg-May-21-11-15-40.421-129     │
│    32  -rw-             4513  May 23 2020 04:15:38 -07:00  cisco4-cfg-May-23-11-15-38.071-131     │
│    34  -rw-             4622  May 28 2020 04:15:40 -07:00  cisco4-cfg-May-28-11-15-40.705-133     │
│ 73297  drwx             4096  May 29 2020 10:38:18 -07:00  .dbpersist                             │
│    33  -rw-             4574  May 24 2020 04:15:37 -07:00  cisco4-cfg-May-24-11-15-37.274-132     │
│ 171025  drwx             4096  May 30 2024 13:43:38 -07:00  license_evlog                         │
│    50  -rw-               10   Nov 5 2025 09:37:40 -08:00  test_file1.txt                         │
│    75  -rw-               24   Jun 3 2022 10:33:24 -07:00  ios_test.txt                           │
│    37  -rw-              124   Jul 9 2021 09:45:54 -07:00  kdfw_cfg_cmds.txt                      │
│    19  -rw-              124  Jul 13 2021 02:45:14 -07:00  config2.cfg                            │
│    38  -rw-              123  Nov 10 2021 20:11:53 -08:00  change_nameservers.txt                 │
│    73  -rw-               25  Jun 23 2023 22:55:34 -07:00  flash:                                 │
│    40  -rw-              125  Mar 21 2021 09:08:48 -07:00  cfg_name_servers_mf.txt                │
│    41  -rw-              124  Mar 22 2021 07:58:24 -07:00  config.txt                             │
│    57  -rw-              124  Mar 23 2021 07:51:24 -07:00  lesson9_config.txt                     │
│    42  -rw-              124  Sep 10 2024 11:16:42 -07:00  cfg_name_servers.txt                   │
│    58  -rw-              124  Mar 21 2021 15:17:31 -07:00  ex1.cfg                                │
│    43  -rw-           104178  Dec 30 2020 06:47:05 -08:00  'Line                                  │
│    44  -rw-              124   Apr 2 2021 02:42:03 -07:00  jall_ns_config.txt                     │
│    65  -rw-               35  Jun 22 2023 11:17:16 -07:00  arista_test.txt                        │
│    79  -rw-              124  Jul 29 2023 19:06:26 -07:00  new_dns.txt                            │
│    56  -rw-              124   Jul 6 2021 08:59:55 -07:00  cfg.txt                                │
│    47  -rw-               10  Dec 19 2026 23:49:27 -08:00  test_file4.txt                         │
│    36  -rw-              124  Apr 24 2023 17:28:32 -07:00  config_changes.txt                     │
│    77  -rw-             7255  Apr 26 2026 04:15:44 -07:00  cisco4-cfg-Apr-26-11-15-44.772-1086    │
│    35  -rw-                0  Aug 15 2021 17:44:25 -07:00  filename                               │
│    49  -rw-              124   Jul 1 2021 22:33:46 -07:00  db_name-server_change.txt              │
│    39  -rw-             7253  Dec 28 2026 04:15:44 -08:00  cisco4-cfg-Dec-28-12-15-43.913-1091    │
│    52  -rw-              114  Jan 27 2021 20:07:39 -08:00  john_test4.txt                         │
│    53  -rw-              114  Jan 27 2021 20:07:39 -08:00  john_test5.txt                         │
│    55  -rw-             7166  Jan 28 2021 21:28:12 -08:00  backup-Ram.txt                         │
│    60  -rw-             7185  Dec 18 2021 03:55:46 -08:00  cdl_cisco_acl.bkup                     │
│    61  -rw-              124  Mar 23 2021 09:05:55 -07:00  reubens_lesson9_config.txt             │
│    74  -rw-              124  Oct 13 2021 17:09:21 -07:00  harini_config.txt                      │
│    59  -rw-             9568  Oct 14 2021 16:37:23 -07:00  hv_show_interfaces.txt                 │
│    72  -rw-              123  Aug 16 2023 01:13:10 -07:00  config_1.txt                           │
│    62  -rw-              124  Mar 23 2021 09:10:56 -07:00  reubens_lesson9_1_config.txt           │
│    63  -rw-              124  Mar 23 2021 09:18:27 -07:00  reubens_lesson9_2_config.txt           │
│    64  -rw-             9580  Mar 23 2021 15:39:19 -07:00  roe_showints.txt                       │
│    78  -rw-              125  Oct 25 2023 09:08:58 -07:00  dns-servers.txt                        │
│    66  -rw-              124  Mar 23 2021 12:21:09 -07:00  ds_config.txt                          │
│    67  -rw-             9574  Mar 23 2021 19:56:33 -07:00  roe_show_interfaces.txt                │
│    71  -rw-                9  Sep 11 2024 05:06:54 -07:00  test_file1_gfior.txt                   │
│    46  -rw-             7331  Nov 29 2026 04:15:38 -08:00  cisco4-cfg-Nov-29-12-15-38.761-1089    │
│    82  -rw-              649  Aug 16 2023 02:01:01 -07:00  show_ip_int_brief_08_16_2023.txt       │
│    54  -rw-             7244  Nov 15 2025 04:15:44 -08:00  cisco4-cfg-Nov-15-12-15-44.445-1082    │
│    76  -rw-              124  Dec 28 2024 07:43:56 -08:00  cfg_name_servers_dc.txt                │
│    68  -rw-             7245  Nov 16 2025 04:15:44 -08:00  cisco4-cfg-Nov-16-12-15-44.379-1083    │
│    84  -rw-              649  Oct 25 2023 10:32:47 -07:00  jd-show_ip_int_brief.txt               │
│    48  -rw-             7331  Aug 26 2026 04:15:38 -07:00  cisco4-cfg-Aug-26-11-15-38.100-1088    │
│    81  -rw-             7295  Dec 27 2026 04:15:42 -08:00  cisco4-cfg-Dec-27-12-15-42.341-1090    │
│    69  -rw-             7330  Mar 10 2026 04:15:46 -07:00  cisco4-cfg-Mar-10-11-15-46.599-1084    │
│    70  -rw-             7275  Mar 14 2026 04:15:42 -07:00  cisco4-cfg-Mar-14-11-15-42.777-1085    │
│    80  -rw-             7255  May 18 2026 04:15:46 -07:00  cisco4-cfg-May-18-11-15-46.590-1087    │
│                                                                                                   │
│ 2885718016 bytes total (1757515776 bytes free)                                                    │
│                                                                                                   │
╰───────────────────────────────────────────────────────────────────────────────────────────────────╯

(py3_venv) [niroshen@norn19a netmiko_prompting]$
(py3_venv) [niroshen@norn19a netmiko_prompting]$ ls
config.yaml  netmiko_prompting.py
(py3_venv) [niroshen@norn19a netmiko_prompting]$
(py3_venv) [niroshen@norn19a netmiko_prompting]$
(py3_venv) [niroshen@norn19a netmiko_prompting]$ vi netmiko_prompting.py
(py3_venv) [niroshen@norn19a netmiko_prompting]$ vi netmiko_prompting.py
(py3_venv) [niroshen@norn19a netmiko_prompting]$
(py3_venv) [niroshen@norn19a netmiko_prompting]$
(py3_venv) [niroshen@norn19a netmiko_prompting]$ cat netmiko_prompting.py
import pdbr  # noqa
from nornir import InitNornir


def netmiko_prompting(task):
    """
    Some commands prompt for confirmation:

    cisco4#del flash:/test_file1.txt
    Delete filename [test_file1.txt]?
    Delete bootflash:/test_file1.txt? [confirm]y
    """

    # Manually create Netmiko connection
    net_connect = task.host.get_connection("netmiko", task.nornir.config)

    filename = "test_file1_gfior.txt"
    del_cmd = f"del flash:/{filename}"

    cmd_list = [del_cmd, "\n", "y"]
    output = ""

    # pdbr.set_trace()
    for cmd in cmd_list:
        # Use timing mode
        output += net_connect.send_command_timing(
            cmd, strip_prompt=False, strip_command=False
        )

    print()
    print("#" * 80)
    print(task.host.name)
    print("---")
    print(output)
    print("#" * 80)
    print()


if __name__ == "__main__":
    # Use a context-manager so connections are gracefully closed
    with InitNornir(config_file="config.yaml") as nr:
        cisco4_nr = nr.filter(name="cisco4")
        cisco4_nr.run(task=netmiko_prompting)
(py3_venv) [niroshen@norn19a netmiko_prompting]$
(py3_venv) [niroshen@norn19a netmiko_prompting]$
(py3_venv) [niroshen@norn19a netmiko_prompting]$ python netmiko_prompting.py

################################################################################
cisco4
---
del flash:/test_file1_gfior.txt
Delete filename [test_file1_gfior.txt]?
Delete bootflash:/test_file1_gfior.txt? [confirm]y
cisco4#
cisco4#
################################################################################

(py3_venv) [niroshen@norn19a netmiko_prompting]$ netmiko-show --cmd "dir" cisco4

╭─ cisco4 ──────────────────────────────────────────────────────────────────────────────────────────╮
│                                                                                                   │
│ Directory of bootflash:/                                                                          │
│                                                                                                   │
│    11  drwx            16384  Aug 17 2018 17:40:38 -07:00  lost+found                             │
│ 48865  drwx             4096  May 30 2024 13:42:22 -07:00  .installer                             │
│ 40721  drwx             4096  Aug 17 2018 17:43:13 -07:00  core                                   │
│ 146593  drwx             4096  May 30 2024 13:43:29 -07:00  .prst_sync                            │
│ 162881  drwx             4096  Aug 17 2018 17:41:50 -07:00  .rollback_timer                       │
│ 81441  drwx            20480   Jan 2 2027 02:35:05 -08:00  tracelogs                              │
│    12  -rw-               30  May 30 2024 13:43:30 -07:00  throughput_monitor_params              │
│ 57009  drwx             4096  Aug 17 2018 17:43:10 -07:00  onep                                   │
│    13  -rw-               34   Oct 1 2018 15:45:15 -07:00  pnp-tech-time                          │
│    14  -rw-            47062   Oct 1 2018 15:45:26 -07:00  pnp-tech-discovery-summary             │
│    15  -rw-        427968764  Aug 17 2018 17:58:49 -07:00  c1100-universalk9_ias.16.08.01.SPA.bin │
│    16  -rw-             7103  Dec 28 2026 04:15:41 -08:00  candidate_config.txt                   │
│    17  -rw-               33  Dec 28 2026 03:33:38 -08:00  merge_config.txt                       │
│    18  -rw-             7253  Dec 28 2026 04:15:43 -08:00  rollback_config.txt                    │
│    20  -rw-             2548  May 17 2019 07:49:22 -07:00  mylog.log                              │
│ 114017  drwx             4096  May 29 2020 09:53:30 -07:00  gs_script                             │
│    22  -rw-           132108  May 30 2024 13:43:08 -07:00  memleak.tcl                            │
│    24  -rw-             4488  May 16 2020 04:15:40 -07:00  cisco4-cfg-May-16-11-15-39.954-125     │
│    25  -rw-             4483  May 17 2020 04:15:38 -07:00  cisco4-cfg-May-17-11-15-38.260-126     │
│    23  -rw-             3296   Apr 1 2024 09:53:20 -07:00  vlan.dat                               │
│    45  -rw-              124  Jun 30 2021 11:47:01 -07:00  name_svrs.txt                          │
│    27  -rw-             4464  May 19 2020 04:15:35 -07:00  cisco4-cfg-May-19-11-15-34.998-128     │
│    28  -rw-        542086804  May 20 2020 11:24:35 -07:00  c1100-universalk9_ias.16.12.03.SPA.bin │
│    31  -rw-             4516  May 22 2020 04:15:36 -07:00  cisco4-cfg-May-22-11-15-35.812-130     │
│    26  -rw-               22  Dec 18 2022 22:17:46 -08:00  test_file.txt                          │
│    29  -rw-             4463  May 18 2020 04:15:37 -07:00  cisco4-cfg-May-18-11-15-36.998-127     │
│    21  -rw-             4564  May 29 2020 04:15:41 -07:00  cisco4-cfg-May-29-11-15-41.526-134     │
│ 65153  drwx             4096  May 29 2020 09:59:03 -07:00  virtual-instance                       │
│    30  -rw-             4552  May 21 2020 04:15:40 -07:00  cisco4-cfg-May-21-11-15-40.421-129     │
│    32  -rw-             4513  May 23 2020 04:15:38 -07:00  cisco4-cfg-May-23-11-15-38.071-131     │
│    34  -rw-             4622  May 28 2020 04:15:40 -07:00  cisco4-cfg-May-28-11-15-40.705-133     │
│ 73297  drwx             4096  May 29 2020 10:38:18 -07:00  .dbpersist                             │
│    33  -rw-             4574  May 24 2020 04:15:37 -07:00  cisco4-cfg-May-24-11-15-37.274-132     │
│ 171025  drwx             4096  May 30 2024 13:43:38 -07:00  license_evlog                         │
│    50  -rw-               10   Nov 5 2025 09:37:40 -08:00  test_file1.txt                         │
│    75  -rw-               24   Jun 3 2022 10:33:24 -07:00  ios_test.txt                           │
│    37  -rw-              124   Jul 9 2021 09:45:54 -07:00  kdfw_cfg_cmds.txt                      │
│    19  -rw-              124  Jul 13 2021 02:45:14 -07:00  config2.cfg                            │
│    38  -rw-              123  Nov 10 2021 20:11:53 -08:00  change_nameservers.txt                 │
│    73  -rw-               25  Jun 23 2023 22:55:34 -07:00  flash:                                 │
│    40  -rw-              125  Mar 21 2021 09:08:48 -07:00  cfg_name_servers_mf.txt                │
│    41  -rw-              124  Mar 22 2021 07:58:24 -07:00  config.txt                             │
│    57  -rw-              124  Mar 23 2021 07:51:24 -07:00  lesson9_config.txt                     │
│    42  -rw-              124  Sep 10 2024 11:16:42 -07:00  cfg_name_servers.txt                   │
│    58  -rw-              124  Mar 21 2021 15:17:31 -07:00  ex1.cfg                                │
│    43  -rw-           104178  Dec 30 2020 06:47:05 -08:00  'Line                                  │
│    44  -rw-              124   Apr 2 2021 02:42:03 -07:00  jall_ns_config.txt                     │
│    65  -rw-               35  Jun 22 2023 11:17:16 -07:00  arista_test.txt                        │
│    79  -rw-              124  Jul 29 2023 19:06:26 -07:00  new_dns.txt                            │
│    56  -rw-              124   Jul 6 2021 08:59:55 -07:00  cfg.txt                                │
│    47  -rw-               10  Dec 19 2026 23:49:27 -08:00  test_file4.txt                         │
│    36  -rw-              124  Apr 24 2023 17:28:32 -07:00  config_changes.txt                     │
│    77  -rw-             7255  Apr 26 2026 04:15:44 -07:00  cisco4-cfg-Apr-26-11-15-44.772-1086    │
│    35  -rw-                0  Aug 15 2021 17:44:25 -07:00  filename                               │
│    49  -rw-              124   Jul 1 2021 22:33:46 -07:00  db_name-server_change.txt              │
│    39  -rw-             7253  Dec 28 2026 04:15:44 -08:00  cisco4-cfg-Dec-28-12-15-43.913-1091    │
│    52  -rw-              114  Jan 27 2021 20:07:39 -08:00  john_test4.txt                         │
│    53  -rw-              114  Jan 27 2021 20:07:39 -08:00  john_test5.txt                         │
│    55  -rw-             7166  Jan 28 2021 21:28:12 -08:00  backup-Ram.txt                         │
│    60  -rw-             7185  Dec 18 2021 03:55:46 -08:00  cdl_cisco_acl.bkup                     │
│    61  -rw-              124  Mar 23 2021 09:05:55 -07:00  reubens_lesson9_config.txt             │
│    74  -rw-              124  Oct 13 2021 17:09:21 -07:00  harini_config.txt                      │
│    59  -rw-             9568  Oct 14 2021 16:37:23 -07:00  hv_show_interfaces.txt                 │
│    72  -rw-              123  Aug 16 2023 01:13:10 -07:00  config_1.txt                           │
│    62  -rw-              124  Mar 23 2021 09:10:56 -07:00  reubens_lesson9_1_config.txt           │
│    63  -rw-              124  Mar 23 2021 09:18:27 -07:00  reubens_lesson9_2_config.txt           │
│    64  -rw-             9580  Mar 23 2021 15:39:19 -07:00  roe_showints.txt                       │
│    78  -rw-              125  Oct 25 2023 09:08:58 -07:00  dns-servers.txt                        │
│    66  -rw-              124  Mar 23 2021 12:21:09 -07:00  ds_config.txt                          │
│    67  -rw-             9574  Mar 23 2021 19:56:33 -07:00  roe_show_interfaces.txt                │
│    46  -rw-             7331  Nov 29 2026 04:15:38 -08:00  cisco4-cfg-Nov-29-12-15-38.761-1089    │
│    82  -rw-              649  Aug 16 2023 02:01:01 -07:00  show_ip_int_brief_08_16_2023.txt       │
│    54  -rw-             7244  Nov 15 2025 04:15:44 -08:00  cisco4-cfg-Nov-15-12-15-44.445-1082    │
│    76  -rw-              124  Dec 28 2024 07:43:56 -08:00  cfg_name_servers_dc.txt                │
│    68  -rw-             7245  Nov 16 2025 04:15:44 -08:00  cisco4-cfg-Nov-16-12-15-44.379-1083    │
│    84  -rw-              649  Oct 25 2023 10:32:47 -07:00  jd-show_ip_int_brief.txt               │
│    48  -rw-             7331  Aug 26 2026 04:15:38 -07:00  cisco4-cfg-Aug-26-11-15-38.100-1088    │
│    81  -rw-             7295  Dec 27 2026 04:15:42 -08:00  cisco4-cfg-Dec-27-12-15-42.341-1090    │
│    69  -rw-             7330  Mar 10 2026 04:15:46 -07:00  cisco4-cfg-Mar-10-11-15-46.599-1084    │
│    70  -rw-             7275  Mar 14 2026 04:15:42 -07:00  cisco4-cfg-Mar-14-11-15-42.777-1085    │
│    80  -rw-             7255  May 18 2026 04:15:46 -07:00  cisco4-cfg-May-18-11-15-46.590-1087    │
│                                                                                                   │
│ 2885718016 bytes total (1757519872 bytes free)                                                    │
│                                                                                                   │
╰───────────────────────────────────────────────────────────────────────────────────────────────────╯

(py3_venv) [niroshen@norn19a netmiko_prompting]$ netmiko-show --cmd "dir" cisco4 | grep gs_script
│ 114017  drwx             4096  May 29 2020 09:53:30 -07:00  gs_script                             │
(py3_venv) [niroshen@norn19a netmiko_prompting]$
(py3_venv) [niroshen@norn19a netmiko_prompting]$
(py3_venv) [niroshen@norn19a netmiko_prompting]$ netmiko-show --cmd "dir" cisco4 | grep test_file1_gfior
(py3_venv) [niroshen@norn19a netmiko_prompting]$
(py3_venv) [niroshen@norn19a netmiko_prompting]$
(py3_venv) [niroshen@norn19a netmiko_prompting]$ python netmiko_prompting.py

################################################################################
cisco4
---
del flash:/test_file1_gfior.txt
Delete filename [test_file1_gfior.txt]?
Delete bootflash:/test_file1_gfior.txt? [confirm]y
%Error deleting bootflash:/test_file1_gfior.txt (No such file or directory)
cisco4#
cisco4#
################################################################################

(py3_venv) [niroshen@norn19a netmiko_prompting]$

