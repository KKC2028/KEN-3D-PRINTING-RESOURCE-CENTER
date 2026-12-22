"""Visible diagnostic installer. Same verified payload and transaction engine."""
import os,sys,argparse,traceback,collections
from pathlib import Path
import ken_core as core
import ken_diagnostics as diag
from ken_notice import TITLE, NOTICE
HERE=Path(__file__).resolve().parent
def log(s):
 print(str(s),flush=True)
 diag.diagnostic(s)
def execute(cat,roots,state,nozzles,install,confirm=input,check=diag.closed,log=log,pilot=False,kinds=core.KINDS):
 log('Detecting native MAX4 test preset folders...')
 found=core.discover(roots)
 if any(len(found[k])!=1 for k in core.KINDS):
  raise ValueError('Expected one active folder for each type; matches: '+str(found))
 dirs=core.targets({k:found[k][0] for k in core.KINDS},roots)
 for k,p in dirs.items():log(f'{k}: {p}')
 selected=cat.pilot() if pilot else cat.select(nozzles,kinds,{p.brand for p in cat.profiles.values()})
 log('Selected profiles: '+str(len(selected)))
 plan=core.plan(selected,dirs);counts=collections.Counter(s for p,s in plan)
 log(f"Preview: {counts['new']} new; {counts['identical']} identical; {counts['conflict']} conflicts (skipped).")
 if not install:log('Read-only preview complete. No profiles copied.');return None
 if not counts['new']:log('No new profiles to add. No transaction created.');return None
 if not pilot and confirm('Confirm both MAX4 pilot presets were checked in QIDI Studio. Type PILOT VERIFIED: ').strip()!='PILOT VERIFIED':
  log('Cancelled; pilot verification required.');return None
 check(log)
 log('All profiles are experimental.')
 if confirm('Type INSTALL to confirm backup and installation: ').strip()!='INSTALL':
  log('Cancelled; no profile files changed.');return None
 log('Starting backup and installation transaction...')
 folder,j=diag.install_verified(cat,selected,dirs,roots,state,log,check=check)
 new=collections.Counter(cat.profiles[rec['name']].kind for rec in j['created'] if rec['file'].endswith('.json'))
 log(f"SUCCESS: {new['filament']} filament + {new['process']} process = {sum(new.values())} new profiles; {len(j['skipped'])} skipped; {len(j['created'])} files verified.")
 log('Journal/backup: '+str(folder))
 log('Open QIDI Studio and check User presets > Custom after closing this console.')
 return folder,j
def main():
 ap=argparse.ArgumentParser(description='KEN MAX4 v1.0.3 visible diagnostic installer')
 ap.add_argument('--nozzle',choices=(*core.NOZZLES,'all'),default='0.4')
 ap.add_argument('--pilot',action='store_true',help='Select just the two 0.4 mm pilot presets')
 ap.add_argument('--type',choices=('all','filament','process'),default='all')
 ap.add_argument('--install',action='store_true',help='Enable installation after explicit typed confirmation; default is preview')
 ap.add_argument('--close-studio',action='store_true',help='Offer a separately confirmed normal or force close of QIDI Studio in this Windows session')
 args=ap.parse_args()
 if os.name!='nt':raise SystemExit('Windows only')
 lock=None
 try:
  log('KEN MAX4 installer v1.0.3 console started')
  lock=diag.lock_session()
  cat=core.Catalog(HERE/core.PACKAGE)
  def check(log):
   if args.close_studio and diag.studio_rows(diag.processes(log)):
    normal_approved=False
    def confirm(force,targets):
     nonlocal normal_approved
     log(('FORCE CLOSE can discard unsaved work and interrupt print monitoring. ' if force else 'Save any open work and ensure no active print depends on Studio. ')+str(targets))
     token='FORCE CLOSE' if force else 'CLOSE'
     approved=input('Type '+token+' to proceed: ').strip()==token
     if not force:normal_approved=approved
     return approved
    if not diag.request_close(log,confirm):
     if not normal_approved:raise RuntimeError('Close cancelled; no profiles changed.')
     if input('Studio remains open. Review optional force close? Type YES: ').strip()!='YES' or not diag.request_close(log,confirm,force=True):
      raise RuntimeError('Force close declined or Studio remains open; no profiles changed.')
   diag.closed(log)
  if args.install:
   print(TITLE+'\n\n'+NOTICE,flush=True)
   if input('Type I UNDERSTAND to continue: ').strip()!='I UNDERSTAND':
    log('Cancelled at profile notice; no profiles changed.');return 0
  execute(cat,core.app_roots(),diag.state_dir(),core.NOZZLES if args.nozzle=='all' else [args.nozzle],args.install,check=check,pilot=args.pilot,kinds=core.KINDS if args.type=='all' else [args.type])
  return 0
 except Exception as e:
  print('ERROR: '+str(e),flush=True)
  try:diag.diagnostic(traceback.format_exc())
  except Exception:pass
  traceback.print_exc()
  print('Diagnostics: '+str(diag.state_dir().parent/'Diagnostics.log'))
  return 1
 finally:
  if lock:lock.close()
if __name__=='__main__':sys.exit(main())
