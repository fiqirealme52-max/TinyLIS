import glob,bisect
f=glob.glob('/input/*').pop()
a=map(int,open(f).read().split());n=next
w=open(f'/output/{f[7:-2]}out','w').write
for _ in[0]*n(a):d=[];exec("x=n(a);j=bisect.bisect_left(d,x);d[j:j+1]=x,;"*n(a));w(f'{len(d)}\n')