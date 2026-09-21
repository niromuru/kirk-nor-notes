
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$ git remote -v

eval "$(ssh-agent -s)"

ssh-add ~/.ssh/student_key
fatal: not a git repository (or any of the parent directories): .git
Agent pid 109652
Identity added: /home/niroshen/.ssh/student_key (/home/niroshen/.ssh/student_key)
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$ git remote -v
fatal: not a git repository (or any of the parent directories): .git
(py3_venv) [niroshen@norn19a ~]$ cd kirk-nor-notes/
(py3_venv) [niroshen@norn19a kirk-nor-notes]$ git remote -v
origin  git@github.com:niromuru/kirk-nor-notes.git (fetch)
origin  git@github.com:niromuru/kirk-nor-notes.git (push)
(py3_venv) [niroshen@norn19a kirk-nor-notes]$
(py3_venv) [niroshen@norn19a kirk-nor-notes]$
(py3_venv) [niroshen@norn19a kirk-nor-notes]$ ssh-add ~/.ssh/student_key
Identity added: /home/niroshen/.ssh/student_key (/home/niroshen/.ssh/student_key)
(py3_venv) [niroshen@norn19a kirk-nor-notes]$ ssh -T git@github.com
Hi niromuru! You've successfully authenticated, but GitHub does not provide shell access.
(py3_venv) [niroshen@norn19a kirk-nor-notes]$
(py3_venv) [niroshen@norn19a kirk-nor-notes]$
(py3_venv) [niroshen@norn19a kirk-nor-notes]$ cd class2
(py3_venv) [niroshen@norn19a class2]$ ls
configuration_options  failed_tasks  netmiko_enable  netmiko_save_config  nornir_napalm_plugins  nornir_netmiko_plugins  results
(py3_venv) [niroshen@norn19a class2]$ cd configuration_options/
(py3_venv) [niroshen@norn19a configuration_options]$ ls
base_example.py  base_example_cfg_file.py  base_example_cfg_in_code.py  config.yaml  environment_vars.txt  inventory.yaml  nornir.log
(py3_venv) [niroshen@norn19a configuration_options]$ cat base_example_cfg_file.py
import pdbr  # noqa
from nornir import InitNornir


def main():
    nr = InitNornir(config_file="config.yaml")
    print(nr)
    print(nr.inventory.hosts)
    # pdbr.set_trace()


if __name__ == "__main__":
    main()
(py3_venv) [niroshen@norn19a configuration_options]$
(py3_venv) [niroshen@norn19a configuration_options]$
(py3_venv) [niroshen@norn19a configuration_options]$
(py3_venv) [niroshen@norn19a configuration_options]$
(py3_venv) [niroshen@norn19a configuration_options]$ python base_example_cfg_file.py
<nornir.core.Nornir object at 0x7ff0159e5150>
{'localhost': Host: localhost}
(py3_venv) [niroshen@norn19a configuration_options]$ vibase_example_cfg_file.py
-bash: vibase_example_cfg_file.py: command not found
(py3_venv) [niroshen@norn19a configuration_options]$ vi base_example_cfg_file.py
(py3_venv) [niroshen@norn19a configuration_options]$
(py3_venv) [niroshen@norn19a configuration_options]$
(py3_venv) [niroshen@norn19a configuration_options]$ python base_example_cfg_file.py
<nornir.core.Nornir object at 0x7f1cb4768610>
{'localhost': Host: localhost}
None
> /home/niroshen/kirk-nor-notes/class2/configuration_options/base_example_cfg_file.py(9)main()
      7     print(nr)
      8     print(nr.inventory.hosts)
----> 9     pdbr.set_trace()
     10
     11

(Pdbr) ll
   5 def main():
   6     nr = InitNornir(config_file="config.yaml")
   7     print(nr)
   8     print(nr.inventory.hosts)
❱  9     pdbr.set_trace()
  10
(Pdbr) nr
<nornir.core.Nornir object at 0x7f1cb4768610>
(Pdbr) nr.config
<nornir.core.configuration.Config object at 0x7f1cb3f0d210>
(Pdbr) nr.config.inventory
<nornir.core.configuration.InventoryConfig object at 0x7f1cb0b439c0>
(Pdbr) nr.config.inventory.plugin
'SimpleInventory'
(Pdbr) nr.config.inventory.hosts
*** AttributeError: 'InventoryConfig' object has no attribute 'hosts'
(Pdbr) nr.inventory.hosts
{'localhost': Host: localhost}
(Pdbr) ll
   5 def main():
   6     nr = InitNornir(config_file="config.yaml")
   7     print(nr)
   8     print(nr.inventory.hosts)
❱  9     pdbr.set_trace()
  10
(Pdbr)
(py3_venv) [niroshen@norn19a configuration_options]$ ls
base_example.py  base_example_cfg_file.py  base_example_cfg_in_code.py  config.yaml  environment_vars.txt  inventory.yaml  nornir.log
(py3_venv) [niroshen@norn19a configuration_options]$ vi base_example_cfg_in_code.py
(py3_venv) [niroshen@norn19a configuration_options]$ cat config.yaml
---
inventory:
  plugin: SimpleInventory
  options:
    host_file: inventory.yaml
(py3_venv) [niroshen@norn19a configuration_options]$ python base_example_cfg_in_code.py
<nornir.core.Nornir object at 0x7f1cf61fdb50>
{'localhost': Host: localhost}
None
> /home/niroshen/kirk-nor-notes/class2/configuration_options/base_example_cfg_in_code.py(14)main()
     12     print(nr)
     13     print(nr.inventory.hosts)
---> 14     pdbr.set_trace()
     15
     16

(Pdbr) ll
   5 def main():
   6     nr = InitNornir(
   7         inventory={
   8             "plugin": "SimpleInventory",
   9             "options": {"host_file": "inventory.yaml"},
  10         }
  11     )
  12     print(nr)
  13     print(nr.inventory.hosts)
❱ 14     pdbr.set_trace()
  15
(Pdbr) nr.inventory.hosts
{'localhost': Host: localhost}
(Pdbr)
(py3_venv) [niroshen@norn19a configuration_options]$
(py3_venv) [niroshen@norn19a configuration_options]$
(py3_venv) [niroshen@norn19a configuration_options]$ cat environment_vars.txt
export NORNIR_INVENTORY_PLUGIN="SimpleInventory"
export NORNIR_INVENTORY_OPTIONS='{"host_file": "inventory.yaml"}'
(py3_venv) [niroshen@norn19a configuration_options]$
(py3_venv) [niroshen@norn19a configuration_options]$ export NORNIR_INVENTORY_PLUGIN="SimpleInventory"
export NORNIR_INVENTORY_OPTIONS='{"host_file": "inventory.yaml"}'
(py3_venv) [niroshen@norn19a configuration_options]$ echo NORNIR
NORNIR
(py3_venv) [niroshen@norn19a configuration_options]$ printenv
SHELL=/bin/bash
NETBOX_TOKEN=63aa375e2590159ca3171c5269931043b85d33cf
HISTCONTROL=ignoredups
SYSTEMD_COLORS=false
HISTSIZE=1000
HOSTNAME=norn19a
SSH_AUTH_SOCK=/tmp/ssh-XXXXXX98Uxg7/agent.109651
SSH_AGENT_PID=109652
PWD=/home/niroshen/kirk-nor-notes/class2/configuration_options
LOGNAME=niroshen
XDG_SESSION_TYPE=tty
MOTD_SHOWN=pam
HOME=/home/niroshen
LANG=C.UTF-8
LS_COLORS=rs=0:di=01;34:ln=01;36:mh=00:pi=40;33:so=01;35:do=01;35:bd=40;33;01:cd=40;33;01:or=40;31;01:mi=01;37;41:su=37;41:sg=30;43:ca=30;41:tw=30;42:ow=34;42:st=37;44:ex=01;32:*.tar=01;31:*.tgz=01;31:*.arc=01;31:*.arj=01;31:*.taz=01;31:*.lha=01;31:*.lz4=01;31:*.lzh=01;31:*.lzma=01;31:*.tlz=01;31:*.txz=01;31:*.tzo=01;31:*.t7z=01;31:*.zip=01;31:*.z=01;31:*.dz=01;31:*.gz=01;31:*.lrz=01;31:*.lz=01;31:*.lzo=01;31:*.xz=01;31:*.zst=01;31:*.tzst=01;31:*.bz2=01;31:*.bz=01;31:*.tbz=01;31:*.tbz2=01;31:*.tz=01;31:*.deb=01;31:*.rpm=01;31:*.jar=01;31:*.war=01;31:*.ear=01;31:*.sar=01;31:*.rar=01;31:*.alz=01;31:*.ace=01;31:*.zoo=01;31:*.cpio=01;31:*.7z=01;31:*.rz=01;31:*.cab=01;31:*.wim=01;31:*.swm=01;31:*.dwm=01;31:*.esd=01;31:*.jpg=01;35:*.jpeg=01;35:*.mjpg=01;35:*.mjpeg=01;35:*.gif=01;35:*.bmp=01;35:*.pbm=01;35:*.pgm=01;35:*.ppm=01;35:*.tga=01;35:*.xbm=01;35:*.xpm=01;35:*.tif=01;35:*.tiff=01;35:*.png=01;35:*.svg=01;35:*.svgz=01;35:*.mng=01;35:*.pcx=01;35:*.mov=01;35:*.mpg=01;35:*.mpeg=01;35:*.m2v=01;35:*.mkv=01;35:*.webm=01;35:*.webp=01;35:*.ogm=01;35:*.mp4=01;35:*.m4v=01;35:*.mp4v=01;35:*.vob=01;35:*.qt=01;35:*.nuv=01;35:*.wmv=01;35:*.asf=01;35:*.rm=01;35:*.rmvb=01;35:*.flc=01;35:*.avi=01;35:*.fli=01;35:*.flv=01;35:*.gl=01;35:*.dl=01;35:*.xcf=01;35:*.xwd=01;35:*.yuv=01;35:*.cgm=01;35:*.emf=01;35:*.ogv=01;35:*.ogx=01;35:*.aac=01;36:*.au=01;36:*.flac=01;36:*.m4a=01;36:*.mid=01;36:*.midi=01;36:*.mka=01;36:*.mp3=01;36:*.mpc=01;36:*.ogg=01;36:*.ra=01;36:*.wav=01;36:*.oga=01;36:*.opus=01;36:*.spx=01;36:*.xspf=01;36:
VIRTUAL_ENV=/home/niroshen/VENV/py3_venv
SSH_CONNECTION=80.177.207.80 49421 172.30.0.126 22
NORNIR_INVENTORY_OPTIONS={"host_file": "inventory.yaml"}
NORNIR_PASSWORD=88newclass
DJANGO_SETTINGS_MODULE=djproject.settings
XDG_SESSION_CLASS=user
SELINUX_ROLE_REQUESTED=
PYTHONPATH=/home/niroshen/python-libs:/home/niroshen/DJANGOX/djproject/
TERM=xterm
LESSOPEN=||/usr/bin/lesspipe.sh %s
USER=niroshen
SELINUX_USE_CURRENT_RANGE=
SHLVL=1
XDG_SESSION_ID=16
VIRTUAL_ENV_PROMPT=(py3_venv)
NORNIR_INVENTORY_PLUGIN=SimpleInventory
XDG_RUNTIME_DIR=/run/user/1005
S_COLORS=auto
PS1=(py3_venv) [\u@\h \W]\$
SSH_CLIENT=80.177.207.80 49421 22
which_declare=declare -f
PATH=/home/niroshen/VENV/py3_venv/bin:/home/niroshen/netmiko_tools/netmiko_tools:/home/niroshen/bin:/usr/local/bin:/usr/bin:/usr/local/sbin:/usr/sbin
SELINUX_LEVEL_REQUESTED=
PYTHONWARNINGS=ignore::Warning
DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/1005/bus
MAIL=/var/spool/mail/niroshen
SSH_TTY=/dev/pts/0
OLDPWD=/home/niroshen/kirk-nor-notes/class2
BASH_FUNC_which%%=() {  ( alias;
 eval ${which_declare} ) | /usr/bin/which --tty-only --read-alias --read-functions --show-tilde --show-dot "$@"
}
_=/usr/bin/printenv
(py3_venv) [niroshen@norn19a configuration_options]$
(py3_venv) [niroshen@norn19a configuration_options]$
(py3_venv) [niroshen@norn19a configuration_options]$ printenv | grep NORNIR
NORNIR_INVENTORY_OPTIONS={"host_file": "inventory.yaml"}
NORNIR_PASSWORD=88newclass
NORNIR_INVENTORY_PLUGIN=SimpleInventory
(py3_venv) [niroshen@norn19a configuration_options]$ python base_example.py
<nornir.core.Nornir object at 0x7f7684746f50>
None
> /home/niroshen/kirk-nor-notes/class2/configuration_options/base_example.py(9)main()
      7     nr = InitNornir()
      8     print(nr)
----> 9     pdbr.set_trace()
     10
     11

(Pdbr) nr
<nornir.core.Nornir object at 0x7f7684746f50>
(Pdbr) ll
   6 def main():
   7     nr = InitNornir()
   8     print(nr)
❱  9     pdbr.set_trace()
  10
(Pdbr) nr.inventory.hosts
{'localhost': Host: localhost}
(Pdbr) nr.config.inventory.plugin
'SimpleInventory'
(Pdbr) nr.config.inventory.hosts
*** AttributeError: 'InventoryConfig' object has no attribute 'hosts'
(Pdbr)
*** AttributeError: 'InventoryConfig' object has no attribute 'hosts'
(Pdbr) nr.config.inventory.hosts
*** AttributeError: 'InventoryConfig' object has no attribute 'hosts'
(Pdbr)
(py3_venv) [niroshen@norn19a configuration_options]$
(py3_venv) [niroshen@norn19a configuration_options]$
(py3_venv) [niroshen@norn19a configuration_options]$
(py3_venv) [niroshen@norn19a configuration_options]$
(py3_venv) [niroshen@norn19a configuration_options]$ cd ../results/
(py3_venv) [niroshen@norn19a results]$ ls
hosts.yaml  ipdb.txt  results_example.py
(py3_venv) [niroshen@norn19a results]$ pip list
Package                      Version
---------------------------- ----------
aiofiles                     25.1.0
aiohappyeyeballs             2.7.1
aiohttp                      3.14.3
aiohttp-swagger              1.0.16
aiosignal                    1.4.0
annotated-types              0.8.0
ansible                      11.11.0
ansible-compat               26.8.0
ansible-core                 2.18.10
ansible-lint                 26.8.0
ansible-pylibssh             1.4.0
astroid                      4.0.4
asttokens                    3.0.2
async-lru                    2.3.0
attrs                        26.1.0
backcall                     0.2.0
bcrypt                       5.0.0
black                        26.5.1
bracex                       3.0.1
cachetools                   7.1.7
certifi                      2026.7.22
cffi                         2.1.1
chardet                      4.0.0
charset-normalizer           3.5.1
ciscoconfparse               1.5.46
click                        8.4.2
colorama                     0.4.6
cryptography                 50.0.1
decorator                    5.3.1
dict2xml                     1.7.8
dill                         0.4.1
distlib                      0.4.3
distro                       1.9.0
dnspython                    2.8.0
et_xmlfile                   2.0.0
executing                    2.2.1
f5-icontrol-rest             1.3.13
filelock                     3.32.4
flake8                       7.3.0
frozenlist                   1.8.0
future                       1.0.0
genie                        23.10
genie.libs.clean             23.10
genie.libs.conf              23.10
genie.libs.filetransferutils 23.10
genie.libs.health            23.10
genie.libs.ops               23.10
genie.libs.parser            23.10
genie.libs.sdk               23.10
gitdb                        4.0.12
GitPython                    3.1.60
grpcio                       1.83.0
idna                         3.19
importlib_metadata           9.0.0
iniconfig                    2.3.0
invoke                       3.0.3
ipdb                         0.13.13
ipython                      7.31.1
ipython_pygments_lexers      1.1.1
isort                        8.0.1
jedi                         0.20.0
Jinja2                       3.1.6
jsonpickle                   4.1.2
jsonrpclib                   0.2.1
jsonschema                   4.26.0
jsonschema-specifications    2025.9.1
junit-xml                    1.9
junos-eznc                   2.8.2
loguru                       0.7.3
lxml                         6.1.2
markdown-it-py               4.2.0
MarkupSafe                   3.0.3
matplotlib-inline            0.2.2
mccabe                       0.7.0
mdurl                        0.1.2
multidict                    6.7.1
mypy_extensions              1.1.0
napalm                       5.2.0
ncclient                     0.7.0
netaddr                      1.3.0
netmiko                      4.7.0
netutils                     1.18.0
nornir                       3.6.0
nornir-ansible               2023.12.28
nornir_jinja2                1.0.0
nornir_napalm                0.6.0
nornir-netbox                0.3.0
nornir-netmiko               1.0.1
nornir-utils                 0.3.0
ntc_templates                9.2.0
nxapi-plumbing               0.5.2
openpyxl                     3.1.5
packaging                    26.3
paramiko                     4.0.0
parso                        0.8.7
passlib                      1.7.4
pathspec                     1.1.1
pdbr                         0.9.8
pep8                         1.7.1
pexpect                      4.9.0
pickleshare                  0.7.5
pip                          26.2.1
platformdirs                 4.11.4
pluggy                       1.6.0
ply                          3.11
prettytable                  3.18.0
prompt_toolkit               3.0.53
propcache                    0.5.2
protobuf                     7.36.0
psutil                       7.2.2
ptyprocess                   0.7.0
pure_eval                    0.2.3
pyasn1                       0.4.8
pyats                        23.10
pyats.aereport               23.10
pyats.aetest                 23.10
pyats.async                  23.10
pyats.connections            23.10
pyats.datastructures         23.10
pyats.easypy                 23.10
pyats.kleenex                23.10
pyats.log                    23.10
pyats.reporter               23.10
pyats.results                23.10
pyats.tcl                    23.10
pyats.topology               23.10
pyats.utils                  23.10
pycodestyle                  2.14.0
pycparser                    3.0
pydantic                     2.13.4
pydantic_core                2.46.4
pydocstyle                   6.3.0
pyeapi                       1.0.4
pyflakes                     3.4.0
pyftpdlib                    2.2.0
pygal                        3.1.3
Pygments                     2.21.0
pylama                       8.4.1
pylint                       4.0.7
PyNaCl                       1.6.2
pynetbox                     7.8.0
pyparsing                    3.3.2
pyproject-api                1.11.0
pyserial                     3.5
pysmi-lextudio               1.4.3
pysnmp                       7.1.29
pysnmp-lextudio              5.0.29
pysnmpcrypto                 0.0.4
pytest                       9.1.1
python-discovery             1.5.3
python-engineio              3.14.2
python-socketio              4.6.1
pytokens                     0.4.1
PyYAML                       6.0.3
referencing                  0.37.0
requests                     2.34.2
resolvelib                   1.0.1
rest.connector               23.10
rich                         15.0.0
rpds-py                      2026.6.3
ruamel.yaml                  0.19.1
ruamel.yaml.clib             0.2.15
scp                          0.16.1
setuptools                   65.5.1
six                          1.17.0
smmap                        5.0.3
snowballstemmer              3.1.1
stack-data                   0.6.3
subprocess-tee               0.4.2
textfsm                      2.1.0
tftpy                        0.8.0
tomli_w                      1.2.0
tomlkit                      0.15.1
tox                          4.60.1
tqdm                         4.70.0
traitlets                    5.16.1
transitions                  0.9.3
ttp                          0.10.1
ttp_templates                0.5.11
typing_extensions            4.16.0
typing-inspection            0.4.4
unicon                       23.10
unicon.plugins               23.10
urllib3                      2.7.0
virtualenv                   21.7.5
wcmatch                      11.0.1
wcwidth                      0.8.2
wheel                        0.48.0
xmltodict                    1.0.4
yamllint                     1.38.0
yamlloader                   1.6.0
yang.connector               23.10
yarl                         1.24.5
zipp                         4.1.0
(py3_venv) [niroshen@norn19a results]$ ls
hosts.yaml  ipdb.txt  results_example.py
(py3_venv) [niroshen@norn19a results]$ cd ~
(py3_venv) [niroshen@norn19a ~]$ ls
VENV            ansible-hosts.ini  config.yaml   config_old.yaml  kirk-nor-notes  nornir.log        notes          python-libs
ansible-extras  collateral         config2.yaml  inventory        netmiko_tools   nornir_inventory  ntc-templates  tmp_ansible
(py3_venv) [niroshen@norn19a ~]$ pip freeze > requirements.txt
(py3_venv) [niroshen@norn19a ~]$ cat requirements.txt
aiofiles==25.1.0
aiohappyeyeballs==2.7.1
aiohttp==3.14.3
aiohttp-swagger==1.0.16
aiosignal==1.4.0
annotated-types==0.8.0
ansible==11.11.0
ansible-compat==26.8.0
ansible-core==2.18.10
ansible-lint==26.8.0
ansible-pylibssh==1.4.0
astroid==4.0.4
asttokens==3.0.2
async-lru==2.3.0
attrs==26.1.0
backcall==0.2.0
bcrypt==5.0.0
black==26.5.1
bracex==3.0.1
cachetools==7.1.7
certifi==2026.7.22
cffi==2.1.1
chardet==4.0.0
charset-normalizer==3.5.1
ciscoconfparse==1.5.46
click==8.4.2
colorama==0.4.6
cryptography==50.0.1
decorator==5.3.1
dict2xml==1.7.8
dill==0.4.1
distlib==0.4.3
distro==1.9.0
dnspython==2.8.0
et_xmlfile==2.0.0
executing==2.2.1
f5-icontrol-rest==1.3.13
filelock==3.32.4
flake8==7.3.0
frozenlist==1.8.0
future==1.0.0
genie==23.10
genie.libs.clean==23.10
genie.libs.conf==23.10
genie.libs.filetransferutils==23.10
genie.libs.health==23.10
genie.libs.ops==23.10
genie.libs.parser==23.10
genie.libs.sdk==23.10
gitdb==4.0.12
GitPython==3.1.60
grpcio==1.83.0
idna==3.19
importlib_metadata==9.0.0
iniconfig==2.3.0
invoke==3.0.3
ipdb==0.13.13
ipython==7.31.1
ipython_pygments_lexers==1.1.1
isort==8.0.1
jedi==0.20.0
Jinja2==3.1.6
jsonpickle==4.1.2
jsonrpclib==0.2.1
jsonschema==4.26.0
jsonschema-specifications==2025.9.1
junit-xml==1.9
junos-eznc==2.8.2
loguru==0.7.3
lxml==6.1.2
markdown-it-py==4.2.0
MarkupSafe==3.0.3
matplotlib-inline==0.2.2
mccabe==0.7.0
mdurl==0.1.2
multidict==6.7.1
mypy_extensions==1.1.0
napalm==5.2.0
ncclient==0.7.0
netaddr==1.3.0
netmiko==4.7.0
netutils==1.18.0
nornir==3.6.0
nornir-ansible==2023.12.28
nornir-netbox==0.3.0
nornir-netmiko==1.0.1
nornir-utils==0.3.0
nornir_jinja2==1.0.0
nornir_napalm==0.6.0
ntc_templates==9.2.0
nxapi-plumbing==0.5.2
openpyxl==3.1.5
packaging==26.3
paramiko==4.0.0
parso==0.8.7
passlib==1.7.4
pathspec==1.1.1
pdbr==0.9.8
pep8==1.7.1
pexpect==4.9.0
pickleshare==0.7.5
platformdirs==4.11.4
pluggy==1.6.0
ply==3.11
prettytable==3.18.0
prompt_toolkit==3.0.53
propcache==0.5.2
protobuf==7.36.0
psutil==7.2.2
ptyprocess==0.7.0
pure_eval==0.2.3
pyasn1==0.4.8
pyats==23.10
pyats.aereport==23.10
pyats.aetest==23.10
pyats.async==23.10
pyats.connections==23.10
pyats.datastructures==23.10
pyats.easypy==23.10
pyats.kleenex==23.10
pyats.log==23.10
pyats.reporter==23.10
pyats.results==23.10
pyats.tcl==23.10
pyats.topology==23.10
pyats.utils==23.10
pycodestyle==2.14.0
pycparser==3.0
pydantic==2.13.4
pydantic_core==2.46.4
pydocstyle==6.3.0
pyeapi==1.0.4
pyflakes==3.4.0
pyftpdlib==2.2.0
pygal==3.1.3
Pygments==2.21.0
pylama==8.4.1
pylint==4.0.7
PyNaCl==1.6.2
pynetbox==7.8.0
pyparsing==3.3.2
pyproject-api==1.11.0
pyserial==3.5
pysmi-lextudio==1.4.3
pysnmp==7.1.29
pysnmp-lextudio==5.0.29
pysnmpcrypto==0.0.4
pytest==9.1.1
python-discovery==1.5.3
python-engineio==3.14.2
python-socketio==4.6.1
pytokens==0.4.1
PyYAML==6.0.3
referencing==0.37.0
requests==2.34.2
resolvelib==1.0.1
rest.connector==23.10
rich==15.0.0
rpds-py==2026.6.3
ruamel.yaml==0.19.1
ruamel.yaml.clib==0.2.15
scp==0.16.1
six==1.17.0
smmap==5.0.3
snowballstemmer==3.1.1
stack-data==0.6.3
subprocess-tee==0.4.2
textfsm==2.1.0
tftpy==0.8.0
tomli_w==1.2.0
tomlkit==0.15.1
tox==4.60.1
tqdm==4.70.0
traitlets==5.16.1
transitions==0.9.3
ttp==0.10.1
ttp_templates==0.5.11
typing-inspection==0.4.4
typing_extensions==4.16.0
unicon==23.10
unicon.plugins==23.10
urllib3==2.7.0
virtualenv==21.7.5
wcmatch==11.0.1
wcwidth==0.8.2
xmltodict==1.0.4
yamllint==1.38.0
yamlloader==1.6.0
yang.connector==23.10
yarl==1.24.5
zipp==4.1.0
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$