"""Install only the named theme assets and explicitly requested preferences."""
from pathlib import Path
import argparse, os, re, shutil, tempfile, hashlib, stat, time
root=Path(__file__).resolve().parent
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--activate',action='store_true',help='Select GTK 2, 3 and 4. Full installs also select Kvantum and Konsole.')
parser.add_argument('--dry-run',action='store_true',help='Show the plan without writing')
parser.add_argument('--gtk-only',action='store_true',help='Install only dark GTK 2, 3 and 4. Combine with --activate to select them.')
args=parser.parse_args()
if os.geteuid()==0: raise SystemExit('Run as your normal desktop user without sudo.')
home=Path.home()
def xdg(key,default):
 p=Path(os.environ.get('XDG_'+key+'_HOME') or home/default)
 if not p.is_absolute():raise SystemExit('Expected an absolute XDG path')
 return p
data=xdg('DATA','.local/share')
conf=xdg('CONFIG','.config')
state=xdg('STATE','.local/state')/'graphite-blackness'
def check(ok,msg):
 if not ok:raise SystemExit(msg)
for row in (root/'SHA256SUMS').read_text().splitlines():
 digest,name=row.split('  ',1)
 check(hashlib.sha256((root/name).read_bytes()).hexdigest()==digest,'Package file changed or damaged: '+name)
targets=['color-schemes/GraphiteBlack.colors','plasma/desktoptheme/Graphite-black',
 'plasma/look-and-feel/local.graphite.black','aurorae/themes/Graphite-black',
 'aurorae/themes/Graphite-black-round','themes/Graphite-Blackness',
 'konsole/GraphiteBlack.colorscheme','konsole/GraphiteBlack.profile']
jobs=[]
def present(p):return p.exists() or p.is_symlink()
def snapshot(p):
 if p.is_symlink():return None
 if p.is_file():return {'':p.read_bytes()}
 if not p.is_dir(): return None
 values={}
 for f in p.rglob('*'):
  if f.is_symlink():return None
  if f.is_file():values[str(f.relative_to(p))]=f.read_bytes()
 return values
def schedule(group,rel,content):
 dest={'share':data,'home':home,'config':conf}[group]/rel
 if snapshot(dest)==content:return
 check(not dest.is_symlink(),'Refusing to replace a symlink: '+str(dest))
 if present(dest):check(dest.is_file()==('' in content),'Unexpected file type: '+str(dest))
 jobs.append((dest,Path(group)/rel,content))
for group,rel in [('share',x) for x in targets]+[('config','Kvantum/GraphiteBlack')]:
 if args.gtk_only and rel!='themes/Graphite-Blackness':continue
 src=root/group/rel
 content=snapshot(src)
 check(content,'Missing or linked package component: '+rel)
 schedule(group,rel,content)
# GTK 2 also searches the older ~/.themes path.
legacy='.themes/Graphite-Blackness/gtk-2.0'
gtk2='themes/Graphite-Blackness/gtk-2.0'
if (home/legacy).resolve()!=(data/gtk2).resolve():
 check(not (home/'.themes/Graphite-Blackness').is_symlink(),'Check your linked legacy theme directory before installing')
 schedule('home',legacy,snapshot(root/'share'/gtk2))
def select_gtk2():
 path=home/'.gtkrc-2.0'
 if path.is_symlink() or (path.exists() and not path.is_file()):
  print('Skipped linked or unusual ~/.gtkrc-2.0. Select Graphite-Blackness in GTK settings.')
  return
 text=path.read_text() if path.exists() else ''
 # Leave other GTK application and style rules alone.
 target='gtk-theme-name="Graphite-Blackness"'
 pattern=r'(?m)^[ \t]*gtk-theme-name[ \t]*=[ \t]*"[^"\n]*"[ \t]*(?=#|$)'
 if re.search(pattern,text):
  text=re.sub(pattern,target+' ',text)
 else:
  if text and not text.endswith('\n'):text+='\n'
  text+=target+' \n'
 schedule('home','.gtkrc-2.0',{'':text.encode()})
def edit(rel,section,settings):
 path=conf/rel
 check(not path.is_symlink() and (not path.exists() or path.is_file()),'Check linked or unusual settings file: '+str(path))
 lines=path.read_text().splitlines() if path.exists() else []
 title='['+section+']'
 idx=[i for i,x in enumerate(lines) if x.strip()==title]
 check(len(idx)<=1,'Duplicate group in '+rel)
 if not idx:lines.extend(([''] if lines else [])+[title])
 start=idx[0]+1 if idx else len(lines)
 end=next((i for i in range(start,len(lines)) if lines[i].lstrip().startswith('[')),len(lines))
 for k,v in settings.items():
  hits=[i for i in range(start,end) if lines[i].partition('=')[0].strip()==k]
  check(len(hits)<=1,'Duplicate key in '+rel)
  if hits:lines[hits[0]]=k+'='+v
  else:
   lines.insert(end,k+'='+v)
   end+=1
 schedule('config',rel,{'':('\n'.join(lines)+'\n').encode()})
if args.activate and not args.gtk_only:
 edit('Kvantum/kvantum.kvconfig','General',{'theme':'GraphiteBlack'})
 edit('konsolerc','Desktop Entry',{'DefaultProfile':'GraphiteBlack.profile'})
if args.activate:
 select_gtk2()
 for ver in ['3','4']:
  edit('gtk-'+ver+'.0/settings.ini','Settings',{'gtk-theme-name':'Graphite-Blackness','gtk-application-prefer-dark-theme':'true'})
for dest,rel,content in jobs: print('Back up and replace' if present(dest) else 'Add',dest)
if not jobs:print('All requested files already match.')
if args.dry_run or not jobs:raise SystemExit()
state.mkdir(parents=True,exist_ok=True)
backup=Path(tempfile.mkdtemp(prefix=time.strftime('%Y%m%d-%H%M%S-'),dir=state))
print('Backup folder',backup)
done=[]
try:
 for dest,rel,content in jobs:
  dest.parent.mkdir(parents=True,exist_ok=True)
  with tempfile.TemporaryDirectory(dir=dest.parent,prefix='.graphite-') as tmp:
   stage=Path(tmp)/'new'
   for filename,raw in content.items():
    target=stage/filename if filename else stage
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_bytes(raw)
    if not filename and dest.is_file():target.chmod(stat.S_IMODE(dest.stat().st_mode)&0o777)
    elif rel.parts[0]=='config':target.chmod(0o600)
   saved=None
   if present(dest):
    saved=backup/rel
    saved.parent.mkdir(parents=True,exist_ok=True)
    shutil.move(str(dest),str(saved))
   done.append((dest,saved))
   stage.rename(dest)
   check(snapshot(dest)==content,'Verification failed: '+str(dest))
except BaseException:
 for dest,saved in reversed(done):
  if dest.is_dir():shutil.rmtree(dest)
  elif present(dest):dest.unlink()
  if saved:shutil.move(str(saved),str(dest))
 raise
if args.gtk_only:print('Verified GTK files. Restart affected applications.')
else:print('Verified installed files. Reopen System Settings and select Graphite Black under Global Theme. Keep your desktop layout.')
