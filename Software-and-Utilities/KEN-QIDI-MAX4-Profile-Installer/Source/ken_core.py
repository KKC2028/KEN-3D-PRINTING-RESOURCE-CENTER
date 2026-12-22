"""Local-only profile installer core. Standard library only."""
import csv, hashlib, io, json, os, pathlib, re, shutil, stat, tempfile, uuid, zipfile
from datetime import datetime
from dataclasses import dataclass
P=pathlib.Path
PACKAGE='KEN_QIDI_MAX4_Public_Profile_Library_v1.0.1.zip'
EXPECTED_HASH='54dfc9c5194fe0131b0df2cca4d2905989001315ed1c5b7f5df34ca06036174a'
NOZZLES=('0.2','0.4','0.6','0.8')
KINDS=('filament','process')
PILOT=('KEN SUNLU PETG @Qidi X-Max 4 0.4 nozzle','KEN 0.20mm Standard 3 Walls 30pct Gyroid @X-Max 4 0.4 nozzle')
def sha(b):return hashlib.sha256(b).hexdigest()
def exists(p):return os.path.lexists(p)
def linked(p):
 s=p.lstat()
 return stat.S_ISLNK(s.st_mode) or bool(getattr(s,'st_file_attributes',0)&0x400)
def normal(p):
 p=P(os.path.abspath(p))
 for x in (p,*p.parents):
  if exists(x) and linked(x):raise ValueError('Linked/reparse path blocked: '+str(x))
 return p
def inside(p,r):
 try:p.relative_to(r);return True
 except ValueError:return False
def read_regular(p):
 p=normal(p)
 if not p.is_file():raise ValueError('Not a regular file: '+str(p))
 return p.read_bytes()
@dataclass(frozen=True)
class Profile:
 name:str; kind:str; nozzle:str; brand:str; origin:str; base_id:str; json:bytes; info:bytes
 def files(self):return ((self.name+'.json',self.json),(self.name+'.info',self.info))
class Catalog:
 def __init__(self,path):
  data=read_regular(path)
  if sha(data)!=EXPECTED_HASH:raise ValueError('Profile ZIP checksum mismatch. Obtain an original installer package.')
  self.profiles={}
  with zipfile.ZipFile(io.BytesIO(data)) as z:
   if z.testzip() is not None or len(z.namelist())!=len(set(z.namelist())):raise ValueError('Invalid ZIP')
   for r in csv.DictReader(io.StringIO(z.read('Profile_Manifest.csv').decode('utf-8-sig'))):
    n,k,no,b=r['Profile'],r['Type'],r['Nozzle mm'],r['Brand or category']
    if not n.startswith('KEN ') or re.search(r'[<>:"/\\|?*\x00-\x1f]',n) or n!=n.strip(' .') or k not in KINDS or no not in NOZZLES:raise ValueError('Invalid profile identity')
    if n.casefold() in {x.casefold() for x in self.profiles}:raise ValueError('Duplicate names')
    prefix=f'INSTALL/{no}mm/{k}/{b}/{n}'
    if r['JSON path']!=prefix+'.json' or r['INFO path']!=prefix+'.info':raise ValueError('Bad manifest path')
    j,i=z.read(r['JSON path']),z.read(r['INFO path'])
    if sha(j)!=r['JSON SHA256'] or sha(i)!=r['INFO SHA256']:raise ValueError('Profile checksum mismatch')
    d=json.loads(j)
    if d.get('name')!=n or d.get('inherits')!=r['Native parent'] or d.get('from')!='User' or d.get('version')!='2.7.2.73':raise ValueError('Preset metadata mismatch')
    if d.get('filament_settings_id' if k=='filament' else 'print_settings_id')!=([n] if k=='filament' else n):raise ValueError('Preset ID mismatch')
    info=dict(line.split(' = ',1) for line in i.decode().splitlines())
    if info!={'sync_info':'create','user_id':'','setting_id':'','base_id':r['Base ID'],'updated_time':'0'}:raise ValueError('INFO metadata mismatch')
    self.profiles[n]=Profile(n,k,no,b,r['Origin'],r['Base ID'],j,i)
  if len(self.profiles)!=519:raise ValueError('Wrong profile count')
 def select(self,nozzles,kinds,brands):
  return [p for p in self.profiles.values() if p.nozzle in nozzles and p.kind in kinds and (p.kind=='process' and p.brand=='KEN' or p.brand in brands)]
 def pilot(self):return [self.profiles[n] for n in PILOT]
def app_roots():
 return [normal(os.environ[n]) for n in ('APPDATA','LOCALAPPDATA') if os.environ.get(n)]
# Only actual QIDI Studio application user profiles are valid destinations.
STUDIO_DIRS=frozenset(('qidistudio','qidi studio','qidi-studio'))
FORBIDDEN_DIRS=frozenset(('backup','backups','transactions','system','cache','temp','tmp','archive','archives','reports'))
def user_profile_path(p,roots,kind):
 for r in roots:
  if not inside(p,r):continue
  parts=p.relative_to(r).parts
  if len(parts)!=4:continue
  app,user,profile,leaf=(x.casefold() for x in parts)
  if app in STUDIO_DIRS and user=='user' and profile not in FORBIDDEN_DIRS and leaf==kind:return True
 return False
def validate_dir(p,kind,roots):
 p=normal(p)
 if kind not in KINDS or not p.is_dir() or not user_profile_path(p,roots,kind):
  raise ValueError('Choose an active QIDI Studio user '+kind+' folder (AppData/QIDIStudio/user/<profile>/'+kind+'). Backup, transaction and system folders are prohibited.')
 n='KEN TEST '+kind.upper()
 d=json.loads(read_regular(p/(n+'.json')))
 parent='Generic PLA @Qidi X-Max 4 0.4 nozzle' if kind=='filament' else '0.20mm Standard @X-Max 4'
 if d.get('name')!=n or d.get('version')!='2.7.2.73' or d.get('from')!='User' or d.get('inherits')!=parent:raise ValueError('Test preset does not match target version/type: '+str(p))
 info=dict(x.split(' = ',1) for x in read_regular(p/(n+'.info')).decode().splitlines() if ' = ' in x)
 if info.get('base_id')!=('QFSA90_26' if kind=='filament' else 'GP004'):raise ValueError('Test INFO parent mismatch')
 return p
def targets(dirs,roots):
 d={k:validate_dir(dirs[k],k,roots) for k in KINDS}
 if d['filament'].parent!=d['process'].parent:raise ValueError('Filament and process must be siblings under the same QIDI user profile.')
 return d
def discover(roots):
 found={k:[] for k in KINDS}
 for r in roots:
  if not r.is_dir():continue
  for top in r.iterdir():
   if top.name.casefold() not in STUDIO_DIRS or not top.is_dir() or linked(top):continue
   # Enumerate only app/user/<profile>/<kind>; never recurse into backups.
   for users in top.iterdir():
    if users.name.casefold()!='user' or not users.is_dir() or linked(users):continue
    for profile in users.iterdir():
     if not profile.is_dir() or linked(profile) or profile.name.casefold() in FORBIDDEN_DIRS:continue
     for dest in profile.iterdir():
      k=dest.name.casefold()
      if k not in KINDS or not dest.is_dir() or linked(dest):continue
      try:
       p=validate_dir(dest,k,roots)
       if p not in found[k]:found[k].append(p)
      except (ValueError,OSError):pass
 return found
def plan(profiles,dirs):
 out=[]
 for p in profiles:
  files=[(dirs[p.kind]/n,b) for n,b in p.files()]
  # Check case-insensitive existing names (Windows semantics, also tested on Linux).
  listing={x.name.casefold():x for x in dirs[p.kind].iterdir()}
  existing=[listing.get(x.name.casefold()) for x,b in files]
  if not any(existing):state='new'
  elif all(existing):
   try:state='identical' if all(read_regular(e)==b for e,(x,b) in zip(existing,files)) else 'conflict'
   except (ValueError,OSError):state='conflict'
  else:state='conflict'
  out.append((p,state))
 return out
def journal_write(folder,d):
 folder=normal(folder)
 with tempfile.NamedTemporaryFile(mode='w',encoding='utf8',dir=folder,delete=False) as f:
  tmp=P(f.name);json.dump(d,f,indent=2);f.flush();os.fsync(f.fileno())
 os.replace(tmp,normal(folder/'journal.json'))
def create_file(path,b):
 normal(path)
 with path.open('xb') as f:
  try:f.write(b);f.flush();os.fsync(f.fileno())
  except BaseException:
   f.close()
   # We own this exclusive creation; remove incomplete bytes.
   path.unlink()
   raise
def backup(dirs,folder):
 for k,d in dirs.items():
  dest=folder/'backup'/k;dest.mkdir(parents=True)
  for p in d.iterdir():
   # User preset folders are flat; do not follow directories or links.
   if linked(p):raise ValueError('Linked entry in user profile folder: '+str(p))
   if p.is_file():shutil.copy2(p,dest/p.name)
def new_transaction(state):
 state=normal(state);state.mkdir(parents=True,exist_ok=True)
 dest=state/(datetime.now().strftime('%Y%m%d-%H%M%S')+'-'+uuid.uuid4().hex[:8]);dest.mkdir();return dest
def install(catalog,profiles,dirs,roots,state,log=lambda s:None,writer=create_file):
 dirs=targets(dirs,roots)
 sel=list(profiles)
 if not sel or len({p.name for p in sel})!=len(sel) or any(catalog.profiles.get(p.name)!=p for p in sel):raise ValueError('Invalid selection')
 planned=plan(sel,dirs)
 folder=new_transaction(state)
 j={'format':1,'targets':{k:str(v) for k,v in dirs.items()},'status':'backing up','created':[],'skipped':[]}
 journal_write(folder,j)
 try:
  backup(dirs,folder)
  j['status']='installing';journal_write(folder,j)
  for p,st in planned:
   if st!='new':
    j['skipped'].append({'name':p.name,'reason':st});log(st.upper()+': '+p.name);continue
   # Check again for new conflicting files.
   if plan([p],dirs)[0][1]!='new':raise FileExistsError('Destination changed: '+p.name)
   for n,b in p.files():
    writer(dirs[p.kind]/n,b)
    j['created'].append({'name':p.name,'file':n,'sha256':sha(b)})
    journal_write(folder,j)
   log('INSTALLED: '+p.name)
  j['status']='complete';journal_write(folder,j)
 except BaseException:
  j['status']='failed';journal_write(folder,j)
  rollback(catalog,folder,roots,log)
  raise
 return folder,j
def rollback(catalog,folder,roots,log=lambda s:None):
 folder=normal(folder)
 j=json.loads(read_regular(folder/'journal.json'));dirs=targets(j['targets'],roots)
 groups={}
 for rec in j['created']:
  p=catalog.profiles[rec['name']]
  expected=dict(p.files())
  if rec['file'] not in expected or sha(expected[rec['file']])!=rec['sha256']:raise ValueError('Invalid journal entry')
  groups.setdefault(p.name,[]).append(rec)
 removed=0;protected=0
 for name,rs in groups.items():
  p=catalog.profiles[name]
  # If either file has changed or become a link, preserve the whole pair.
  try:changed=any(exists(dirs[p.kind]/n) and read_regular(dirs[p.kind]/n)!=b for n,b in p.files())
  except (OSError,ValueError):changed=True
  if changed:
   protected+=1;log('PRESERVED (modified): '+name);continue
  for rec in rs:
   path=dirs[p.kind]/rec['file']
   if exists(path):
    if sha(read_regular(path))!=rec['sha256']:raise ValueError('Destination changed during rollback')
    path.unlink();removed+=1
   j['created'].remove(rec);j.setdefault('rollback_records',[]).append(rec);journal_write(folder,j)
  log('ROLLED BACK: '+name)
 j['status']='rolled back' if not protected else 'rollback partial - modified files preserved';journal_write(folder,j)
 return removed,protected
