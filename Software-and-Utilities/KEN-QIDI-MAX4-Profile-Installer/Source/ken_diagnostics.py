"""Shared Windows preflight, persistent diagnostic log, and session lock."""
import csv,io,os,subprocess,datetime
from pathlib import Path
import ken_core as core
def state_dir():
 return core.normal(Path(os.environ['LOCALAPPDATA'])/'KEN QIDI MAX4 Profile Installer'/'Transactions')
def diagnostic(line):
 p=core.normal(state_dir().parent/'Diagnostics.log')
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('a',encoding='utf-8') as f:
  f.write(f'{datetime.datetime.now().isoformat(timespec="seconds")} {line}\n');f.flush()
def lock_session():
 import msvcrt
 p=core.normal(state_dir().parent/'installer.lock');p.parent.mkdir(parents=True,exist_ok=True)
 f=p.open('a+b')
 try:
  f.seek(0,2)
  if f.tell()==0:f.write(b'0');f.flush()
  f.seek(0);msvcrt.locking(f.fileno(),msvcrt.LK_NBLCK,1)
  return f
 except BaseException:
  f.close();raise RuntimeError('Another MAX4 installer session is running; close the GUI and retry.')
KNOWN_STUDIO_IMAGES=frozenset(('qidi-studio.exe','qidistudio.exe','qidi studio.exe'))
def _windows_tool(name,args):
 if os.name!='nt':raise RuntimeError('Windows required')
 exe=Path(os.environ.get('SystemRoot',r'C:\Windows'))/'System32'/name
 return subprocess.run([str(exe),*args],capture_output=True,text=True,errors='replace',timeout=30,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
def processes(log):
 r=_windows_tool('tasklist.exe',['/FO','CSV','/NH'])
 log('tasklist exit code: '+str(r.returncode))
 if r.returncode:raise RuntimeError('tasklist failed: '+(r.stderr.strip() or r.stdout.strip())[:500])
 rows=[]
 for row in csv.reader(io.StringIO(r.stdout)):
  if len(row)>=4 and row[0].lower().endswith('.exe') and row[1].isdigit() and row[3].isdigit():
   rows.append((row[0].lower(),int(row[1]),int(row[3])))
 if not rows:raise RuntimeError('Could not verify running Windows processes.')
 return rows
def studio_rows(rows):
 return [r for r in rows if 'qidi' in r[0] and 'studio' in r[0]]
def close_targets(rows,own_pid):
 session=next((r[2] for r in rows if r[1]==own_pid),None)
 if session is None:raise RuntimeError('Cannot determine installer Windows session; close Studio manually.')
 return [r for r in studio_rows(rows) if r[0] in KNOWN_STUDIO_IMAGES and r[2]==session]
def closed(log):
 log('Checking QIDI Studio is closed.')
 found=studio_rows(processes(log))
 if found:raise RuntimeError('Close QIDI Studio completely: '+', '.join(sorted({r[0] for r in found})))
 log('QIDI Studio process check passed.')
def request_close(log,confirm,force=False):
 # confirm receives the exact mode and displayed target list. No action if declined.
 rows=processes(log);targets=close_targets(rows,os.getpid())
 if not studio_rows(rows):log('QIDI Studio is already closed.');return True
 if not targets:raise RuntimeError('No recognized QIDI Studio process in this session; close Studio manually.')
 if not confirm(force,targets):log('Close request cancelled; no process terminated.');return False
 for image,pid,session in targets:
  # Recheck identity immediately before invoking taskkill; narrow filter and no process tree.
  current=processes(log)
  if (image,pid,session) not in close_targets(current,os.getpid()):
   log(f'Skipping exited or changed process {pid}.');continue
  args=['/PID',str(pid),'/FI','IMAGENAME eq '+image]
  if force:args.append('/F')
  r=_windows_tool('taskkill.exe',args)
  log(f"Close {'forced' if force else 'requested'}: {image} PID {pid}; result {r.returncode}; {(r.stdout or r.stderr).strip()[:400]}")
 # Non-force termination may display a save dialog; user can handle it, then retry.
 import time
 for _ in range(5):
  if not studio_rows(processes(log)):log('QIDI Studio is closed.');return True
  time.sleep(0.5)
 log('QIDI Studio remains open; save any projects and exit it, or explicitly request force close.')
 return False

def install_verified(catalog,profiles,dirs,roots,state,log,check=closed):
 # Recheck Studio immediately before touching the preset folders.
 check(log)
 folder,j=core.install(catalog,profiles,dirs,roots,state,log)
 if j['status']!='complete':raise RuntimeError('Transaction not complete')
 for rec in j['created']:
  p=catalog.profiles[rec['name']]
  if core.sha(core.read_regular(dirs[p.kind]/rec['file']))!=rec['sha256']:
   raise RuntimeError('Post-write verification mismatch; inspect transaction '+str(folder))
 log(f"SUCCESS: {len(j['created'])//2} profiles added; {len(j['skipped'])} skipped; {len(j['created'])} files verified.")
 return folder,j
