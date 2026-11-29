"""Estimate the original signed response, keeping its raw standard deviation in every term."""
from pathlib import Path
from statistics import mean,pstdev
import json,math,sys


def estimate(rows):
    g=mean(r['g'] for r in rows);sd=pstdev(r['raw'] for r in rows)
    def contribution(key):
        center=mean(r[key] for r in rows)
        return mean((r['g']-g)*(r[key]-center) for r in rows)/(g*sd)
    terms={key:contribution(key) for key in ('low','high','cross','short_cross','full','previous','raw')}
    assert abs(terms['low']+terms['high']+terms['cross']-terms['full'])<2e-13
    terms.update(shortened_total=terms['low']+terms['high']+terms['short_cross'],
                 mean_adjoint_product=mean(r['winding_adjoint_product'] for r in rows),g=g,original_sd=sd)
    return terms


def summarize(stream):
    groups=[r['origins'] for r in stream['readings']]
    summary=estimate(sum(groups,[]))
    deleted=[estimate(sum(groups[:i]+groups[i+1:],[])) for i in range(len(groups))]
    summary['leave_one_reading_ranges']={k:[min(r[k] for r in deleted),max(r[k] for r in deleted)]
                                          for k in ('low','high','cross','full','short_cross')}
    return summary


if __name__=='__main__':
    data=json.loads(Path(sys.argv[1]).read_bytes())
    for s in data['streams']:
        print(s['n'],s['start'],json.dumps(summarize(s)))
