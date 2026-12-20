
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$ cd kirk-nor-notes/class4/
(py3_venv) [niroshen@norn19a class4]$ ls
custom_tasks_and_results  my_terminal_logs  napalm_configure  netmiko_config  netmiko_file_copy
(py3_venv) [niroshen@norn19a class4]$ cd netmiko_file_copy/
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ ls
config.yaml  eos  ios  junos  nxos  test_copy1.py  test_copy2.py  test_copy3.py  test_get.py
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ vi test_copy1.py
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ ls ios
test_file1.txt
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ python test_copy1.py
ios/test_file1.txt

----------------------------------------
cisco3
File not transferred: correct file is already on the device
Remote file exists and is correct
----------------------------------------

ios/test_file1.txt

----------------------------------------
cisco4
File not transferred: correct file is already on the device
Remote file exists and is correct
----------------------------------------

(py3_venv) [niroshen@norn19a netmiko_file_copy]$ vi test_copy1.py
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ vi ~/nornir_inventory/defaults.yaml
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ cat ~/nornir_inventory/defaults.yaml
---
username: pyclass
password: 88newclass
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ ssh cisco3.orn19a.lasthop.io
ssh: Could not resolve hostname cisco3.orn19a.lasthop.io: Name or service not known
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ ssh cisco3.norn19a.lasthop.io
ssh: Could not resolve hostname cisco3.norn19a.lasthop.io: Name or service not known
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ cat ~/nornir_inventory/hosts.yaml
---
cisco3:
    hostname: cisco3.lasthop.io
    groups:
      - ios

cisco4:
    hostname: cisco4.lasthop.io
    groups:
      - ios

nxos1:
    hostname: nxos1.lasthop.io
    groups:
      - nxos

nxos2:
    hostname: nxos2.lasthop.io
    groups:
      - nxos

arista1:
    hostname: arista1.lasthop.io
    groups:
      - eos

arista2:
    hostname: arista2.lasthop.io
    groups:
      - eos

arista3:
    hostname: arista3.lasthop.io
    groups:
      - eos

arista4:
    hostname: arista4.lasthop.io
    groups:
      - eos

srx2:
    hostname: srx2.lasthop.io
    groups:
      - junos
(py3_venv) [niroshen@norn19a netmiko_file_copy]$
(py3_venv) [niroshen@norn19a netmiko_file_copy]$
(py3_venv) [niroshen@norn19a netmiko_file_copy]$
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ cat ~/nornir_inventory/defaults.yaml
---
username: pyclass
password: 88newclass
(py3_venv) [niroshen@norn19a netmiko_file_copy]$
(py3_venv) [niroshen@norn19a netmiko_file_copy]$
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ ssh pyclass@cisco3.lasthop.io
(pyclass@cisco3.lasthop.io) Password:
(pyclass@cisco3.lasthop.io) Password:



cisco3#dir
Directory of bootflash:/

   11  drwx            16384  May 28 2018 11:14:59 -07:00  lost+found
32641  drwx             4096  May 13 2026 15:33:14 -07:00  .prst_sync
   12  -rw-        427968764  May 28 2018 11:26:42 -07:00  c1100-universalk9_ias.16.08.01.SPA.bin
73441  drwx             4096  May 13 2026 15:32:09 -07:00  .installer
48961  drwx             4096  Dec 11 2023 18:10:30 -08:00  core
40801  drwx             4096  May 28 2018 11:31:22 -07:00  .rollback_timer
65281  drwx            90112  Dec 19 2026 23:31:55 -08:00  tracelogs
   13  -rw-               30  May 13 2026 15:33:15 -07:00  throughput_monitor_params
122401  drwx             4096  May 28 2018 11:32:46 -07:00  onep
   14  -rw-               34   Oct 1 2018 13:41:53 -07:00  pnp-tech-time
   15  -rw-            58279   Oct 1 2018 13:42:05 -07:00  pnp-tech-discovery-summary
   16  -rw-             1916  Feb 10 2025 13:39:22 -08:00  vlan.dat
   17  -rw-            10789  Dec 15 2026 15:25:49 -08:00  candidate_config.txt
   18  -rw-            11126  Dec 15 2026 15:25:52 -08:00  rollback_config.txt
  139  -rw-               10   Jun 7 2025 15:08:58 -07:00  yes
155041  drwx             4096  Sep 15 2022 02:43:51 -07:00  y
89761  drwx             4096  Feb 19 2019 20:18:33 -08:00  no
   56  -rw-               24   Jun 3 2022 10:33:20 -07:00  ios_test.txt
   63  -rw-                8  Feb 11 2021 14:33:04 -08:00  alTestv1.txt
   19  -rw-             4519  May 15 2020 04:15:39 -07:00  cisco3-cfg-May-15-11-15-39.580-111
   21  -rw-             4747   Oct 5 2019 10:47:56 -07:00  cisco3-cfg-Oct--5-17-47-56.343-0
   24  -rw-            10958  Aug 15 2023 20:36:27 -07:00  running-config
   31  -rw-             4747   Oct 5 2019 10:51:49 -07:00  cisco3-cfg-Oct--5-17-51-49.660-1
   28  -rw-               19  Sep 21 2026 12:22:22 -07:00  test9.txt
   65  -rw-               50   Feb 3 2025 14:06:15 -08:00  test-ktb.txt
  110  -rw-               42  Dec 16 2022 01:23:11 -08:00  \n
   33  -rw-             4747   Oct 5 2019 10:54:26 -07:00  cisco3-cfg-Oct--5-17-54-26.295-2
   32  -rw-               10  Feb 15 2023 10:46:48 -08:00  test_file1.txt
   47  -rw-               98   Mar 9 2021 16:03:40 -08:00  mergeTest.txt
   30  -rw-             4224  Apr 25 2019 04:15:42 -07:00  cisco3-cfg-Apr-25-11-15-42.139-54
   20  -rw-             4127  Apr 26 2019 04:15:44 -07:00  cisco3-cfg-Apr-26-11-15-44.638-55
   26  -rw-             4096  Apr 29 2019 04:15:46 -07:00  cisco3-cfg-Apr-29-11-15-46.198-57
   95  -rw-             2214   Jul 9 2024 05:13:57 -07:00  100_test.py
   61  -rw-               35  Jun 22 2023 11:17:16 -07:00  arista_test.txt
   42  -rw-            10695  Feb 22 2021 19:34:10 -08:00  show_ip_int_brief.txt
   41  -rw-           104178  Dec 30 2020 06:47:05 -08:00  'Line
146882  drwx             4096  Sep 15 2022 02:42:35 -07:00  test3.txt
   22  -rw-             4127  Apr 27 2019 04:15:45 -07:00  cisco3-cfg-Apr-27-11-15-45.453-56
   37  -rw-             4748   Oct 5 2019 11:00:43 -07:00  cisco3-cfg-Oct--5-18-00-43.783-4
   38  -rw-             4547   Oct 5 2019 11:02:39 -07:00  cisco3-cfg-Oct--5-18-02-39.566-5
   39  -rw-             4748   Oct 5 2019 11:04:07 -07:00  cisco3-cfg-Oct--5-18-04-07.058-6
   40  -rw-             4748   Oct 6 2019 00:38:46 -07:00  cisco3-cfg-Oct--6-07-38-46.190-7
   94  -rw-              124  Jul 29 2023 19:06:23 -07:00  new_dns.txt
   97  -rw-               76  Jul 24 2021 10:05:43 -07:00  cfg.txt
   44  -rw-             4748   Oct 6 2019 00:57:52 -07:00  cisco3-cfg-Oct--6-07-57-52.174-8
   45  -rw-             4748   Oct 6 2019 04:15:48 -07:00  cisco3-cfg-Oct--6-11-15-48.317-9
   29  -rw-              124  Apr 24 2023 17:28:24 -07:00  config_changes.txt
   35  -rw-               10  Jul 19 2023 03:27:07 -07:00  test_file1_new.txt
  124  -rw-               17   Mar 5 2024 10:13:59 -08:00  tima.txt
   62  -rw-               25  Jun 23 2023 19:59:08 -07:00  iosvlan.txt
   48  -rw-             4897   Oct 7 2019 10:59:50 -07:00  cisco3-cfg-Oct--7-17-59-50.048-0
   49  -rw-             4897   Oct 7 2019 11:03:38 -07:00  cisco3-cfg-Oct--7-18-03-38.232-0
   50  -rw-             4896   Oct 7 2019 11:07:48 -07:00  cisco3-cfg-Oct--7-18-07-48.591-0
   23  -rw-             4384   Oct 7 2019 11:47:19 -07:00  cisco3-cfg-Oct--7-18-47-19.352-0
   46  -rw-              124  Nov 28 2026 08:14:12 -08:00  merge_config.txt
163201  drwx             4096  Sep 15 2022 02:45:16 -07:00  test4.txt
   87  -rw-               25  Jun 23 2023 22:55:35 -07:00  flash:
   43  -rw-             9542  Jul 30 2023 06:17:01 -07:00  show_interfaces_jjs.txt
   54  -rw-                9  Jun 28 2023 12:43:46 -07:00  test_file.txt
   74  -rw-               21  Nov 22 2022 06:24:38 -08:00  aa_sea.txt
   59  -rw-        542086804  May 19 2020 17:10:59 -07:00  c1100-universalk9_ias.16.12.03.SPA.bin
   89  -rw-               10  Jul 10 2023 00:35:48 -07:00  test-mc.txt
   91  -rw-               10   Jul 9 2023 11:14:05 -07:00  test-js.txt
   53  -rw-             4482  May 10 2020 04:15:36 -07:00  cisco3-cfg-May-10-11-15-35.747-108
   57  -rw-             4452  May 11 2020 04:15:36 -07:00  cisco3-cfg-May-11-11-15-36.522-109
   73  -rw-            12728  Mar 21 2021 04:00:36 -07:00  show_intf_jg.txt
   75  -rw-              124  Sep 10 2024 11:16:34 -07:00  cfg_name_servers.txt
   52  -rw-              124  Oct 13 2021 04:40:57 -07:00  config.txt
   58  -rw-               10   Apr 9 2023 04:54:01 -07:00  test-pdb.txt
   70  -rw-               77  May 26 2022 19:34:11 -07:00  tonyzhang_test2.txt
   64  -rw-            10894  Oct 15 2020 15:15:29 -07:00  myfilecrap6.txt
   55  -rw-             9561  Mar 22 2024 13:19:49 -07:00  show_interfaces_ta.txt
   72  -rw-               17   Dec 7 2020 16:44:31 -08:00  tim5.txt
   67  -rw-               10  Apr 22 2023 15:50:49 -07:00  test-mlt.txt
138721  drwx             4096  May 21 2020 14:57:23 -07:00  gs_script
   68  -rw-           132108  May 13 2026 15:32:53 -07:00  memleak.tcl
97921  drwx             4096  May 21 2020 15:02:55 -07:00  virtual-instance
106081  drwx             4096  May 21 2020 16:13:18 -07:00  .dbpersist
114241  drwx             4096  May 13 2026 15:33:25 -07:00  license_evlog
   80  -rw-               10  Apr 22 2023 15:51:05 -07:00  test-mlt1.txt
   36  -rw-            10695  Mar 21 2021 03:43:15 -07:00  show_interfaces1.txt
   76  -rw-              125  Mar 21 2021 09:08:44 -07:00  cfg_name_servers_mf.txt
   25  -rw-               42  Apr 28 2025 08:01:36 -07:00  test2.txt
   93  -rw-               10  Oct 12 2023 15:40:21 -07:00  test-rtp.txt
   51  -rw-              124  Mar 23 2021 07:51:18 -07:00  lesson9_config.txt
  130  -rw-               24  Nov 29 2021 18:01:16 -08:00  a.txt
   83  -rw-             9558  Apr 24 2023 17:30:17 -07:00  show_interfaces_pdb.txt
   34  -rw-             9574  Jul 12 2021 08:25:08 -07:00  kdfw_show_interfaces.txt
   98  -rw-              730  Mar 27 2021 02:56:20 -07:00  show_ip_int_brief_mf.txt
   77  -rw-            10695  Feb 22 2021 19:34:01 -08:00  show_ip_int_brief.tx
   78  -rw-            10696  Mar 22 2021 04:58:03 -07:00  show_interfaces.txt
   79  -rw-             9580   Feb 3 2025 14:11:50 -08:00  show_interfaces_ktb.txt
   66  -rw-               10  Jul 19 2023 03:35:13 -07:00  test_file2_new.txt
   82  -rw-               77  May 26 2022 19:34:22 -07:00  tonyzhang_test3.txt
   60  -rw-            11126  Dec 13 2026 04:15:43 -08:00  cisco3-cfg-Dec-13-12-15-43.124-1615
   27  -rw-               19  Feb 15 2025 11:09:41 -08:00  test-mp-1.txt
  147  -rw-               50  Feb 22 2025 12:46:26 -08:00  test-mrm.txt
  120  -rw-              124   Apr 2 2021 03:02:08 -07:00  jall-config
   86  -rw-              123  Aug 15 2023 20:17:26 -07:00  config_1.txt
  100  -rw-              124  Jun 30 2021 11:45:44 -07:00  name_svrs.txt
  118  -rw-            10958  Aug 15 2023 20:35:19 -07:00  config_back.txt
  113  -rw-               17   Mar 5 2024 10:08:31 -08:00  test6.txt
   96  -rw-              730   Apr 4 2021 04:47:55 -07:00  jall_show_ip_int_brief.txt
   90  -rw-              124  Jul 13 2021 02:45:09 -07:00  config2.cfg
   92  -rw-               66  Nov 28 2021 20:41:40 -08:00  my_changes.txt
   69  -rw-               10   Jul 9 2025 21:28:37 -07:00  delete_me.txt
  136  -rw-               31   Nov 2 2025 14:06:43 -08:00  mytesttxt.txt
  101  -rw-            10696  Mar 22 2021 08:44:32 -07:00  show_interfaces_aa.txt
  132  -rw-              326  Jul 12 2024 22:25:15 -07:00  test01.py
  103  -rw-            10690  Mar 22 2021 08:05:04 -07:00  show_interfaces_ac.txt

cisco3#del
cisco3#dir boo
cisco3#dir bootflash: | inc test_file
   32  -rw-               10  Feb 15 2023 10:46:48 -08:00  test_file1.txt
   35  -rw-               10  Jul 19 2023 03:27:07 -07:00  test_file1_new.txt
   54  -rw-                9  Jun 28 2023 12:43:46 -07:00  test_file.txt
   66  -rw-               10  Jul 19 2023 03:35:13 -07:00  test_file2_new.txt
   81  -rw-                9  Sep 11 2024 05:06:56 -07:00  test_file1_gfior.txt
  123  -rw-                9   Sep 9 2024 02:06:51 -07:00  test_file30.txt
cisco3#
cisco3#
cisco3#
cisco3#
cisco3#quit
% Bad IP address or host name% Unknown command or computer name, or unable to find computer address
cisco3#
cisco3#
cisco3#exit
Connection to cisco3.lasthop.io closed by remote host.
Connection to cisco3.lasthop.io closed.
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ vi test_copy1.py
(py3_venv) [niroshen@norn19a netmiko_file_copy]$
(py3_venv) [niroshen@norn19a netmiko_file_copy]$
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ cat test_copy1.py
from nornir import InitNornir
from nornir_netmiko import netmiko_file_transfer
from nornir.core.filter import F


def file_copy(task):
    # Obtain the group_name
    group_name = task.host.groups[0].name

    # Set the filename based on the platform (ios, eos, et cetera)
    base_file = "test_file4.txt"
    source_file = f"{group_name}/{base_file}"
    dest_file = base_file
    print(source_file)

    # Transfer the file
    results = task.run(
        netmiko_file_transfer,
        source_file=source_file,
        dest_file=dest_file,
        direction="put",
    )

    print()
    print("-" * 40)
    print(task.host)
    if results[0].changed is False:
        print("File not transferred: correct file is already on the device")

    if results[0].result is True:
        print("Remote file exists and is correct")
    print("-" * 40)
    print()


if __name__ == "__main__":

    nr = InitNornir(
        config_file="config.yaml", runner={"plugin": "serial", "options": {}}
    )
    ios = nr.filter(F(groups__contains="ios"))
    results = ios.run(task=file_copy)
(py3_venv) [niroshen@norn19a netmiko_file_copy]$
(py3_venv) [niroshen@norn19a netmiko_file_copy]$
(py3_venv) [niroshen@norn19a netmiko_file_copy]$
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ python test_copy1.py
ios/test_file4.txt
ios/test_file4.txt
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ ls ios
test_file1.txt
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ mv ios/test_file1.txt ios/test_file4.txt
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ ls ios
test_file4.txt
(py3_venv) [niroshen@norn19a netmiko_file_copy]$ python test_copy1.py
ios/test_file4.txt

----------------------------------------
cisco3
Remote file exists and is correct
----------------------------------------

ios/test_file4.txt

----------------------------------------
cisco4
Remote file exists and is correct
----------------------------------------

(py3_venv) [niroshen@norn19a netmiko_file_copy]$ python test_copy1.py
ios/test_file4.txt

----------------------------------------
cisco3
File not transferred: correct file is already on the device
Remote file exists and is correct
----------------------------------------

ios/test_file4.txt

----------------------------------------
cisco4
File not transferred: correct file is already on the device
Remote file exists and is correct
----------------------------------------

(py3_venv) [niroshen@norn19a netmiko_file_copy]$ netmiko-show --cmd "dir | test_file4.txt" cisco3

╭─ cisco3 ────────────────────────────────╮
│                                         │
│                ^                        │
│ % Invalid input detected at '^' marker. │
│                                         │
│                                         │
╰─────────────────────────────────────────╯

(py3_venv) [niroshen@norn19a netmiko_file_copy]$ netmiko-show --cmd "dir | inc test_file4.txt" cisco3

╭─ cisco3 ──────────────────────────────────────────────────────────────────╮
│                                                                           │
│   137  -rw-               10  Dec 19 2026 23:49:24 -08:00  test_file4.txt │
│                                                                           │
╰───────────────────────────────────────────────────────────────────────────╯

(py3_venv) [niroshen@norn19a netmiko_file_copy]$ netmiko-show --cmd "dir | inc test_file4.txt" cisco

╭─ cisco3 ──────────────────────────────────────────────────────────────────╮
│                                                                           │
│   137  -rw-               10  Dec 19 2026 23:49:24 -08:00  test_file4.txt │
│                                                                           │
╰───────────────────────────────────────────────────────────────────────────╯


╭─ cisco4 ──────────────────────────────────────────────────────────────────╮
│                                                                           │
│    47  -rw-               10  Dec 19 2026 23:49:27 -08:00  test_file4.txt │
│                                                                           │
╰───────────────────────────────────────────────────────────────────────────╯

(py3_venv) [niroshen@norn19a netmiko_file_copy]$

