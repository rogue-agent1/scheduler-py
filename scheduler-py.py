#!/usr/bin/env python3
"""Task scheduler with priorities, dependencies, and topological sort."""
import json, argparse, collections
def topo_sort(tasks):
    graph={}; indegree=collections.Counter()
    for t in tasks:
        name=t["name"]; deps=t.get("deps",[])
        graph[name]=deps
        indegree.setdefault(name,0)
        for d in deps: indegree[name]+=1; graph.setdefault(d,[])
    q=collections.deque([n for n in graph if indegree[n]==0]); order=[]
    while q:
        n=q.popleft(); order.append(n)
        for t in graph:
            if n in graph[t]:
                graph[t]=[d for d in graph[t] if d!=n]
                indegree[t]-=1
                if indegree[t]==0: q.append(t)
    return order if len(order)==len(graph) else None
def main():
    p=argparse.ArgumentParser(); p.add_argument("file")
    sub=p.add_subparsers(dest="cmd")
    sub.add_parser("order"); sub.add_parser("critical"); sub.add_parser("validate")
    args=p.parse_args(); tasks=json.load(open(args.file))
    if args.cmd=="order":
        order=topo_sort(tasks)
        if order:
            for i,t in enumerate(order): print(f"{i+1}. {t}")
        else: print("CYCLE DETECTED")
    elif args.cmd=="validate":
        names={t["name"] for t in tasks}
        for t in tasks:
            for d in t.get("deps",[]):
                if d not in names: print(f"Missing dep: {t['name']} -> {d}")
        if topo_sort(tasks) is None: print("CYCLE DETECTED")
        else: print("Valid")
if __name__ == "__main__": main()
