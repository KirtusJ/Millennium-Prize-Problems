"""Check every deposited finite Wilson reading and report stream-level diagnostics."""
import json
from pathlib import Path
import numpy as np


def main():
    data=json.loads(Path(__file__).with_name('pilot-data.json').read_bytes())
    out=[]
    for run in data:
        n=run['side']
        assert [row['sweep'] for row in run['records']]==list(range(36,65,4))
        v=np.array([row['slice_sums'] for row in run['records']])
        assert v.shape==(8,4,n) and np.isfinite(v).all()
        h=np.sum(v[:,:3],axis=1);q=v[:,3]
        def correl(x,k):return float(np.mean(x*np.roll(x,k,axis=1)))
        # Mean vanishes by parity in the ensemble. Retain all measured signs.
        out.append(dict(side=n,start=run['start'],samples=v.shape[0],
             average_plaquette=float(np.mean([r['average_plaquette'] for r in run['records']])),
             magnetic_contact=correl(h,0),magnetic_lag1=correl(h,1),
             clover_contact=correl(q,0),clover_lag2=correl(q,2),
             spatial_gram_eigenvalues=np.linalg.eigvalsh(np.einsum('sik,sjk->ij',v[:,:3],v[:,:3])/(8*n)).tolist()))
    print(json.dumps(out))
if __name__=='__main__':
    main()
