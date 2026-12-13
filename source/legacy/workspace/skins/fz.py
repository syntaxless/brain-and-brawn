import re
TAG=re.compile(r'<[^>]+>')
def fz(s,a,b):
    pat=r'(?:<[^>]+>)*'.join(re.escape(c) for c in a)
    n=[0]
    def r(m):
        n[0]+=1
        return b+''.join(TAG.findall(m.group(0)))
    return re.sub(pat,r,s),n[0]
