import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path.home()/"workspace/greenhorn-reject-20261227/selector"))
from selector import Selector
recipes = pathlib.Path.home()/"workspace/synergy-brainstorming-greenhorn/RECIPES"
catalog = (pathlib.Path.home()/"workspace/greenhorn-reject-20261227/selector/prompt-catalog.jsonl").read_text().splitlines()
sel = Selector(str(recipes), catalog)
data = json.loads(pathlib.Path("tasks-v2.json").read_text())
rows=[]
for kind in ("match","nomatch"):
    for t in data[kind]:
        d = sel.decide(t["task"])
        rows.append(dict(id=t["id"], kind=kind, oracle=t.get("oracle"),
            top=d["chosen"]["id"], score=d["chosen"]["adj"], margin=d["margin"],
            verdict=d["verdict"], uncovered=len(d["uncovered"]),
            second=d["ranked"][1]["id"], second_score=d["ranked"][1]["adj"]))
for r in rows: print(r)
def evalrule(name, fn):
    m=[r for r in rows if r["kind"]=="match"]; n=[r for r in rows if r["kind"]=="nomatch"]
    ok_m=sum(1 for r in m if fn(r) and r["top"]==r["oracle"])
    wrong_m=sum(1 for r in m if fn(r) and r["top"]!=r["oracle"])
    withheld=len(m)-ok_m-wrong_m
    false_acc=sum(1 for r in n if fn(r))
    print(f"{name}: match_correct_accept={ok_m}/{len(m)} wrong_accept={wrong_m} withheld={withheld} nomatch_false_accept={false_acc}/{len(n)}")
evalrule("current >=0.12", lambda r: r["score"]>=0.12)
evalrule("band plain >=0.09", lambda r: r["score"]>=0.09)
evalrule("band >=0.09 + margin>=0.02", lambda r: r["score"]>=0.12 or (r["score"]>=0.09 and r["margin"]>=0.02))
evalrule("band >=0.09 + margin>=0.03", lambda r: r["score"]>=0.12 or (r["score"]>=0.09 and r["margin"]>=0.03))
evalrule("band >=0.09 + no-uncovered", lambda r: r["score"]>=0.12 or (r["score"]>=0.09 and r["uncovered"]==0))
evalrule("band >=0.09 + margin>=0.02 + no-uncovered", lambda r: r["score"]>=0.12 or (r["score"]>=0.09 and r["margin"]>=0.02 and r["uncovered"]==0))
pathlib.Path("results-v2.json").write_text(json.dumps(rows,indent=1))
