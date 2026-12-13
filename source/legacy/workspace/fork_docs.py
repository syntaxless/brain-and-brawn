import re,sys
skin=sys.argv[1]
CFG={
'modern':dict(head='Bebas Neue',label='Barlow Condensed',body='Courier Prime',files=[('Bebas Neue','bebas.woff2'),('Barlow Condensed','barlow.woff2'),('Courier Prime','courier.woff2')],
  edition='Modern',cover_title='BRAIN &amp; BRAWN',cvt_tf='uppercase',cvt_size='54pt',cap='uppercase',
  hh='''h1,h2{font-family:'Bebas Neue',sans-serif;letter-spacing:.07em;font-weight:400;text-transform:uppercase;color:#fff;background:#000;text-align:center;position:relative;margin:0;
 box-shadow:inset 0 0 0 1.5pt #000,inset 0 0 0 2.4pt #fff;break-after:avoid}
h2{font-size:23pt;line-height:1;padding:6pt 28pt 3pt;margin:14pt 0 8pt}
h2::before,h2::after,h1::before,h1::after{content:"";position:absolute;top:50%;width:6pt;height:6pt;background:#fff;transform:translateY(-50%)}
h2::before,h1::before{left:12pt}h2::after,h1::after{right:12pt}''',
  cvo='''.cvt::before,.cvt::after{content:"";position:absolute;top:50%;width:11pt;height:11pt;background:#fff;transform:translateY(-50%)}''',
  extra='.cols h2{font-size:19pt;padding:6pt 24pt 3pt}.qrh h1{font-size:36pt;padding:8pt 36pt 4pt}.cover h1{font-size:60pt}body{zoom:.91}'),
'victorian':dict(head='Pirata One',label='Cinzel',body='IM Fell English',files=[('Pirata One','pirata.woff2'),('Cinzel','cinzel.woff2'),('IM Fell English','fellen.woff2')],
  edition='Victorian',cover_title='Brain &amp; Brawn',cvt_tf='none',cvt_size='54pt',cap='capitalize',
  hh='''h1,h2{clip-path:polygon(0 0,100% 0,calc(100% - 11pt) 50%,100% 100%,0 100%,11pt 50%);font-family:'Pirata One',serif;letter-spacing:.03em;font-weight:400;text-transform:capitalize;color:#fff;background:#000;text-align:center;position:relative;margin:0;
 box-shadow:inset 0 0 0 1.5pt #000,inset 0 0 0 2.5pt #fff;break-after:avoid}
h2{font-size:23pt;line-height:1;padding:6pt 30pt 3pt;margin:14pt 0 8pt}
h2::before,h2::after,h1::before,h1::after{content:"\\\\2726";position:absolute;top:50%;font:400 9pt/1 "DejaVu Sans",sans-serif;color:#fff;transform:translateY(-50%)}
h2::before,h1::before{left:15pt}h2::after,h1::after{right:15pt}''',
  cvo='''.cvt::before,.cvt::after{content:"\\\\2726";position:absolute;top:50%;font:400 16pt/1 "DejaVu Sans",sans-serif;color:#fff;transform:translateY(-50%)}''',
  extra='.cols h2{font-size:19pt;padding:6pt 26pt 3pt}.qrh h1{font-size:36pt;padding:8pt 40pt 4pt}.cover h1{font-size:60pt}.qrh h1,.cvt{text-transform:capitalize}body{zoom:1.05}')}[skin]
S=open('docs-scifi/build.py').read()
# fonts
S=S.replace("(('Orbitron','orbitron.woff2'),('Rajdhani','rajdhani.woff2'),('Share Tech Mono','sharetech.woff2'))",repr(tuple(CFG['files'])))
S=S.replace("'Orbitron'",f"'{CFG['head']}'").replace("'Rajdhani'",f"'{CFG['label']}'").replace("'Share Tech Mono'",f"'{CFG['body']}'")
S=S.replace('"Share Tech Mono"',f'"{CFG["body"]}"')
# heading block
i=S.index("h1,h2{clip-path"); j=S.index("h2::before,h1::before{left:11pt}h2::after,h1::after{right:11pt}")+len("h2::before,h1::before{left:11pt}h2::after,h1::after{right:11pt}")
S=S[:i]+CFG['hh']+S[j:]
# cover
S=S.replace('BRAIN &amp; BRAWN',CFG['cover_title']).replace('A Rules-Lite Sci-Fi Framework for Chaos and Consequence',f"A Rules-Lite {CFG['edition']} Framework for Chaos and Consequence")
S=S.replace(".cvt{font:400 44pt/1",f".cvt{{font:400 {CFG['cvt_size']}/1").replace("text-transform:uppercase;text-align:center;white-space:nowrap;border:2.5pt","text-transform:"+CFG['cvt_tf']+";text-align:center;white-space:nowrap;border:2.5pt")
a=S.index('.cvt::before,.cvt::after{content:"\\\\25B0'); b=S.index('\n',a)
S=S[:a]+CFG['cvo']+S[b:]
S=S.replace('.cvt::before{left:20pt}.cvt::after{right:20pt}','.cvt::before{left:22pt}.cvt::after{right:22pt}')
S=S.replace('.tag strong{',CFG['extra']+'\n.tag strong{',1)
if skin=='modern':
    S=S.replace("src:url(data:font/woff2;base64,{b64(f)}) format('woff2')}}\" for n,f in","src:url(data:font/woff2;base64,{b64(f)}) format('woff2')}}\" for n,f in",1)
open(f'docs-{skin}/build.py','w').write(S)
C=open('docs-scifi/conv.py').read().replace('scifi.xml',f'{skin}.xml');open(f'docs-{skin}/conv.py','w').write(C)
P=open('docs-scifi/pdf.py').read()
P=P.replace('docs-scifi',f'docs-{skin}').replace('Brain-and-Brawn-SciFi-',f"Brain-and-Brawn-{CFG['edition']}-").replace('Brain &amp; Brawn: Sci-Fi',f"Brain &amp; Brawn: {CFG['edition']}")
P=P.replace("'Rajdhani'",f"'{CFG['label']}'").replace('rajdhani.woff2',{'modern':'barlow.woff2','victorian':'cinzel.woff2'}[skin])
open(f'docs-{skin}/pdf.py','w').write(P)
print('forked',skin)
