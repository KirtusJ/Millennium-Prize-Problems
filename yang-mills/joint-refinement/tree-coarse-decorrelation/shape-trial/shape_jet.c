/* Exact product-sphere first derivatives and summed second derivatives.
   The Python caller supplies a topologically sorted quaternion expression and
   a sparse list of the input links on which each node depends. */
#ifdef _WIN32
#define EXPORT __declspec(dllexport)
#else
#define EXPORT
#endif

typedef struct { double s, x, y, z; } Q;

static Q add(Q a, Q b) {
    return (Q){a.s+b.s, a.x+b.x, a.y+b.y, a.z+b.z};
}
static Q scale(Q a, double c) {
    return (Q){a.s*c, a.x*c, a.y*c, a.z*c};
}
static Q mul(Q a, Q b) {
    return (Q){a.s*b.s-a.x*b.x-a.y*b.y-a.z*b.z,
        a.s*b.x+a.x*b.s-a.y*b.z+a.z*b.y,
        a.s*b.y+a.y*b.s-a.z*b.x+a.x*b.z,
        a.s*b.z+a.z*b.s-a.x*b.y+a.y*b.x};
}
static Q linear(int op, Q a, Q b) {
    if (op==2) return (Q){a.s,-a.x,-a.y,-a.z};
    if (op==3) return (Q){0,a.x,a.y,a.z};
    if (op==4) return scale(add(a,b),0.5);
    return add(a,scale(b,-1));
}

/* node=(op,left,right,first,support size); map=(left gradient,right gradient).
   Leaf left is its input-link index. Output links follow the root support. */
EXPORT void shape_eval(int batch, int links, int nodes, const int *node,
        const int *map, const Q *input, Q *val, Q *lap, Q *grad, double *out) {
    const Q zero={0,0,0,0};
    const Q basis[3]={{0,1,0,0},{0,0,1,0},{0,0,0,1}};
    for (int sample=0; sample<batch; ++sample) {
        for (int i=0; i<nodes; ++i) {
            const int *row=node+5*i;
            int op=row[0], a=row[1], b=row[2], first=row[3], count=row[4];
            if (op==0) {
                val[i]=input[sample*links+a];
                lap[i]=scale(val[i],-3);
                for (int j=0;j<3;++j) grad[3*first+j]=mul(val[i],basis[j]);
                continue;
            }
            int product=(op==1);
            val[i]=product ? mul(val[a],val[b]) : linear(op,val[a],val[b]);
            lap[i]=product ? add(mul(lap[a],val[b]),mul(val[a],lap[b]))
                           : linear(op,lap[a],lap[b]);
            Q cross=zero;
            for (int k=first;k<first+count;++k) {
                int u=map[2*k], v=map[2*k+1];
                for (int j=0;j<3;++j) {
                    Q da=u<0 ? zero : grad[3*u+j], db=v<0 ? zero : grad[3*v+j];
                    if (product) {
                        Q d=u<0 ? zero : mul(da,val[b]);
                        if (v>=0) d=add(d,mul(val[a],db));
                        if (u>=0 && v>=0) cross=add(cross,mul(da,db));
                        grad[3*k+j]=d;
                    } else grad[3*k+j]=linear(op,da,db);
                }
            }
            if (product) lap[i]=add(lap[i],scale(cross,2));
        }
        double *result=out+sample*(2+3*links);
        result[0]=val[nodes-1].s;
        result[1]=lap[nodes-1].s;
        int first=node[5*(nodes-1)+3];
        for (int k=0;k<3*links;++k) result[2+k]=grad[3*first+k].s;
    }
}
