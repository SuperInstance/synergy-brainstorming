import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path.home()/"workspace/greenhorn-reject-20261227/selector"))
from selector import Selector
sel = Selector(str(pathlib.Path.home()/"workspace/synergy-brainstorming-greenhorn/RECIPES"),
  (pathlib.Path.home()/"workspace/greenhorn-reject-20261227/selector/prompt-catalog.jsonl").read_text().splitlines())
data=json.loads((pathlib.Path.home()/"workspace/greenhorn-heldout/tasks.json").read_text())
print(data.keys())
rows=[]
for kind in data:
    if not isinstance(data[kind],list): continue
    for t in data[kind]:
        d=sel.decide(t["task"])
        rows.append((t["id"],kind,t.get("oracle"),d["chosen"]["id"],d["chosen"]["adj"],d["margin"],len(d["uncovered"])))
        print(rows[-1])
