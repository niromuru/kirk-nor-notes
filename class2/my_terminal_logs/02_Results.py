
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$
(py3_venv) [niroshen@norn19a ~]$ mv requirements.txt kirk-nor-notes/
(py3_venv) [niroshen@norn19a ~]$ cd kirk-nor-notes/class2/results/
(py3_venv) [niroshen@norn19a results]$ ls
hosts.yaml  ipdb.txt  results_example.py
(py3_venv) [niroshen@norn19a results]$
(py3_venv) [niroshen@norn19a results]$
(py3_venv) [niroshen@norn19a results]$ cat ipdb.txt
$ python results_example.py
--Return--
None
> /home/carl/results/results_example.py(14)main()
     13     result = mulresult[0]
---> 14     ipdb.set_trace()
     15

ipdb> dir()
['__return__', 'aggresult', 'mulresult', 'nr', 'result']
ipdb> type(aggresult)
<class 'nornir.core.task.AggregatedResult'>
ipdb> dir(aggresult)
['__class__', '__contains__', '__delattr__', '__delitem__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getitem__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__iter__', '__le__', '__len__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__setitem__', '__sizeof__', '__str__', '__subclasshook__', '__weakref__', 'clear', 'copy', 'failed', 'failed_hosts', 'fromkeys', 'get', 'items', 'keys', 'name', 'pop', 'popitem', 'raise_on_error', 'setdefault', 'update', 'values']
ipdb> aggresult.items()
dict_items([('localhost', MultiResult: [Result: "example_task"]), ('localhost1', MultiResult: [Result: "example_task"]), ('localhost2', MultiResult: [Result: "example_task"]), ('localhost3', MultiResult: [Result: "example_task"])])
ipdb> mulresult
MultiResult: [Result: "example_task"]
ipdb> type(mulresult)
<class 'nornir.core.task.MultiResult'>
ipdb> dir(mulresult)
['__add__', '__class__', '__contains__', '__delattr__', '__delitem__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattr__', '__getattribute__', '__getitem__', '__gt__', '__hash__', '__iadd__', '__imul__', '__init__', '__init_subclass__', '__iter__', '__le__', '__len__', '__lt__', '__module__', '__mul__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__reversed__', '__rmul__', '__setattr__', '__setitem__', '__sizeof__', '__str__', '__subclasshook__', '__weakref__', 'append', 'changed', 'clear', 'copy', 'count', 'extend', 'failed', 'index', 'insert', 'name', 'pop', 'raise_on_error', 'remove', 'reverse', 'sort']
ipdb> type(result)
<class 'nornir.core.task.Result'>
ipdb> dir(result)
['__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', '__weakref__', 'changed', 'diff', 'exception', 'failed', 'host', 'name', 'result', 'severity_level', 'stderr', 'stdout']
ipdb> result.host
Host: localhost2
ipdb> result.result
'This is a nornir task executed against localhost2'
ipdb> result.failed
False
ipdb>
(py3_venv) [niroshen@norn19a results]$ cat hosts.yaml
---
localhost:
  hostname: localhost
localhost1:
  hostname: localhost1
localhost2:
  hostname: localhost2
localhost3:
  hostname: localhost3
(py3_venv) [niroshen@norn19a results]$ ls
hosts.yaml  ipdb.txt  results_example.py
(py3_venv) [niroshen@norn19a results]$ vi results_example.py
(py3_venv) [niroshen@norn19a results]$
(py3_venv) [niroshen@norn19a results]$
(py3_venv) [niroshen@norn19a results]$ python results_example.py
Traceback (most recent call last):
  File "/home/niroshen/kirk-nor-notes/class2/results/results_example.py", line 19, in <module>
    main()
  File "/home/niroshen/kirk-nor-notes/class2/results/results_example.py", line 10, in main
    nr = InitNornir()
         ^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/init_nornir.py", line 73, in InitNornir
    inventory=load_inventory(config),
              ^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/init_nornir.py", line 22, in load_inventory
    inv = inventory_plugin(**config.inventory.options).load()
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/niroshen/VENV/py3_venv/lib64/python3.11/site-packages/nornir/plugins/inventory/simple.py", line 110, in load
    with open(self.host_file, "r", encoding=self.encoding) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'inventory.yaml'
(py3_venv) [niroshen@norn19a results]$ printevn | grep NORNIR
-bash: printevn: command not found
(py3_venv) [niroshen@norn19a results]$ printenv | grep NORNIR
NORNIR_INVENTORY_OPTIONS={"host_file": "inventory.yaml"}
NORNIR_PASSWORD=88newclass
NORNIR_INVENTORY_PLUGIN=SimpleInventory
(py3_venv) [niroshen@norn19a results]$
(py3_venv) [niroshen@norn19a results]$
(py3_venv) [niroshen@norn19a results]$ vi printenv
(py3_venv) [niroshen@norn19a results]$
(py3_venv) [niroshen@norn19a results]$
(py3_venv) [niroshen@norn19a results]$
(py3_venv) [niroshen@norn19a results]$ printenv | grep NORNIR
NORNIR_INVENTORY_OPTIONS={"host_file": "inventory.yaml"}
NORNIR_PASSWORD=88newclass
NORNIR_INVENTORY_PLUGIN=SimpleInventory
(py3_venv) [niroshen@norn19a results]$ unset NORNIR_INVENTORY_OPTIONS
(py3_venv) [niroshen@norn19a results]$ printenv | grep NORNIR
NORNIR_PASSWORD=88newclass
NORNIR_INVENTORY_PLUGIN=SimpleInventory
(py3_venv) [niroshen@norn19a results]$ python results_example.py
This is a nornir task executed against localhost2
--Return--
None
> /home/niroshen/kirk-nor-notes/class2/results/results_example.py(15)main()
     14     print(result)
---> 15     ipdb.set_trace()
     16

ipdb> nr
<nornir.core.Nornir object at 0x7f298e33dfd0>
ipdb> ll
      9 def main():
     10     nr = InitNornir()
     11     aggresult = nr.run(task=example_task)
     12     mulresult = aggresult["localhost2"]
     13     result = mulresult[0]
     14     print(result)
---> 15     ipdb.set_trace()
     16

ipdb> dir
<built-in function dir>
ipdb> dir()
['__return__', 'aggresult', 'mulresult', 'nr', 'result']
ipdb> aggresult.items()
dict_items([('localhost', MultiResult: [Result: "example_task"]), ('localhost1', MultiResult: [Result: "example_task"]), ('localhost2', MultiResult: [Result: "example_task"]), ('localhost3', MultiResult: [Result: "example_task"])])
ipdb> aggresult.keys()
dict_keys(['localhost', 'localhost1', 'localhost2', 'localhost3'])
ipdb> mulresult.keys()
*** AttributeError: 'Result' object has no attribute 'keys'
ipdb> mulresult
MultiResult: [Result: "example_task"]
ipdb> mulresult[0]
Result: "example_task"
ipdb> result
Result: "example_task"
ipdb> dir(result)
['__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', '__weakref__', 'changed', 'diff', 'exception', 'failed', 'host', 'name', 'result', 'severity_level', 'stderr', 'stdout']
ipdb>
['__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', '__weakref__', 'changed', 'diff', 'exception', 'failed', 'host', 'name', 'result', 'severity_level', 'stderr', 'stdout']
ipdb>
['__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', '__weakref__', 'changed', 'diff', 'exception', 'failed', 'host', 'name', 'result', 'severity_level', 'stderr', 'stdout']
ipdb> result.host
Host: localhost2
ipdb>
Host: localhost2
ipdb>
Host: localhost2
ipdb> result.result
'This is a nornir task executed against localhost2'
ipdb> dir(result)
['__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', '__weakref__', 'changed', 'diff', 'exception', 'failed', 'host', 'name', 'result', 'severity_level', 'stderr', 'stdout']
ipdb>
['__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', '__weakref__', 'changed', 'diff', 'exception', 'failed', 'host', 'name', 'result', 'severity_level', 'stderr', 'stdout']
ipdb> dir(mulresult)
['__add__', '__class__', '__class_getitem__', '__contains__', '__delattr__', '__delitem__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattr__', '__getattribute__', '__getitem__', '__getstate__', '__gt__', '__hash__', '__iadd__', '__imul__', '__init__', '__init_subclass__', '__iter__', '__le__', '__len__', '__lt__', '__module__', '__mul__', '__ne__', '__new__', '__orig_bases__', '__reduce__', '__reduce_ex__', '__repr__', '__reversed__', '__rmul__', '__setattr__', '__setitem__', '__sizeof__', '__str__', '__subclasshook__', '__weakref__', 'append', 'changed', 'clear', 'copy', 'count', 'extend', 'failed', 'index', 'insert', 'name', 'pop', 'raise_on_error', 'remove', 'reverse', 'sort']
ipdb>
['__add__', '__class__', '__class_getitem__', '__contains__', '__delattr__', '__delitem__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattr__', '__getattribute__', '__getitem__', '__getstate__', '__gt__', '__hash__', '__iadd__', '__imul__', '__init__', '__init_subclass__', '__iter__', '__le__', '__len__', '__lt__', '__module__', '__mul__', '__ne__', '__new__', '__orig_bases__', '__reduce__', '__reduce_ex__', '__repr__', '__reversed__', '__rmul__', '__setattr__', '__setitem__', '__sizeof__', '__str__', '__subclasshook__', '__weakref__', 'append', 'changed', 'clear', 'copy', 'count', 'extend', 'failed', 'index', 'insert', 'name', 'pop', 'raise_on_error', 'remove', 'reverse', 'sort']
ipdb>
['__add__', '__class__', '__class_getitem__', '__contains__', '__delattr__', '__delitem__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattr__', '__getattribute__', '__getitem__', '__getstate__', '__gt__', '__hash__', '__iadd__', '__imul__', '__init__', '__init_subclass__', '__iter__', '__le__', '__len__', '__lt__', '__module__', '__mul__', '__ne__', '__new__', '__orig_bases__', '__reduce__', '__reduce_ex__', '__repr__', '__reversed__', '__rmul__', '__setattr__', '__setitem__', '__sizeof__', '__str__', '__subclasshook__', '__weakref__', 'append', 'changed', 'clear', 'copy', 'count', 'extend', 'failed', 'index', 'insert', 'name', 'pop', 'raise_on_error', 'remove', 'reverse', 'sort']
ipdb> dir(result)
['__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', '__weakref__', 'changed', 'diff', 'exception', 'failed', 'host', 'name', 'result', 'severity_level', 'stderr', 'stdout']
ipdb>
['__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', '__weakref__', 'changed', 'diff', 'exception', 'failed', 'host', 'name', 'result', 'severity_level', 'stderr', 'stdout']
ipdb> ll
      9 def main():
     10     nr = InitNornir()
     11     aggresult = nr.run(task=example_task)
     12     mulresult = aggresult["localhost2"]
     13     result = mulresult[0]
     14     print(result)
---> 15     ipdb.set_trace()
     16

ipdb> dir(result)
['__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', '__weakref__', 'changed', 'diff', 'exception', 'failed', 'host', 'name', 'result', 'severity_level', 'stderr', 'stdout']
ipdb> result.name
'example_task'
ipdb> result.failed
False
ipdb> result.change
*** AttributeError: 'Result' object has no attribute 'change'
ipdb> result.changed
False
ipdb> result.diff
''
ipdb>
