"""KEN QIDI MAX4 Profile Installer v1.0.3 - Windows GUI, Python 3.10+."""
import os, sys, csv, io, subprocess, threading, traceback
from pathlib import Path
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import ken_core as core
import ken_diagnostics as diag
from ken_notice import TITLE, NOTICE

HERE=Path(__file__).resolve().parent
class App:
 def __init__(self,root):
  self.root=root; root.title('KEN QIDI MAX4 | Profile Installer v1.0.3');root.geometry('900x720');root.minsize(740,620)
  self.catalog=core.Catalog(HERE/core.PACKAGE);self.roots=core.app_roots()
  self.state=core.normal(Path(os.environ['LOCALAPPDATA'])/'KEN QIDI MAX4 Profile Installer'/'Transactions')
  self.lock=diag.lock_session()
  self.root.report_callback_exception=self.callback_error
  self.busy=False; self.acknowledged=False
  style=ttk.Style();style.theme_use('clam');style.configure('TButton',padding=7);style.configure('Title.TLabel',font=('Segoe UI',19,'bold'),foreground='#163f36');style.configure('TLabel',font=('Segoe UI',10));style.configure('TLabelframe.Label',font=('Segoe UI',10,'bold'))
  main=ttk.Frame(root,padding=16);main.pack(fill='both',expand=True)
  ttk.Label(main,text='KEN QIDI MAX4 Profile Installer',style='Title.TLabel').pack(anchor='w')
  ttk.Label(main,text='QIDI Studio 02.07.02.73  |  519 experimental profiles  |  Local-only, no administrator required').pack(anchor='w',pady=(2,10))
  target=ttk.LabelFrame(main,text='1. Existing user preset folders',padding=8);target.pack(fill='x')
  self.paths={k:tk.StringVar() for k in core.KINDS}
  for k in core.KINDS:
   r=ttk.Frame(target);r.pack(fill='x',pady=2);ttk.Label(r,text=k.title(),width=10).pack(side='left');ttk.Entry(r,textvariable=self.paths[k]).pack(side='left',fill='x',expand=True);ttk.Button(r,text='Browse',command=lambda k=k:self.browse(k)).pack(side='left',padx=4)
  r=ttk.Frame(target);r.pack(fill='x',pady=3)
  ttk.Button(r,text='Detect KEN TEST folders',command=self.detect).pack(side='left')
  ttk.Button(r,text='Close QIDI Studio / Task killer',command=self.close_studio).pack(side='left',padx=8)
  ttk.Button(r,text='Profile notice',command=lambda:self.notice(False)).pack(side='left')
  options=ttk.LabelFrame(main,text='2. Select profiles',padding=8);options.pack(fill='x',pady=6)
  r=ttk.Frame(options);r.pack(fill='x');ttk.Label(r,text='Nozzle:').pack(side='left')
  self.no={n:tk.BooleanVar(value=n=='0.4') for n in core.NOZZLES}
  for n,v in self.no.items():ttk.Checkbutton(r,text=n+' mm',variable=v,command=self.count).pack(side='left',padx=8)
  ttk.Button(r,text='All nozzles',command=self.all_nozzles).pack(side='left',padx=4)
  r=ttk.Frame(options);r.pack(fill='x');ttk.Label(r,text='Type:').pack(side='left')
  self.kind={k:tk.BooleanVar(value=True) for k in core.KINDS}
  for k,v in self.kind.items():ttk.Checkbutton(r,text=k.title(),variable=v,command=self.count).pack(side='left',padx=8)
  ttk.Label(options,text='Brands (KEN general process presets are included when Process is selected):').pack(anchor='w',pady=(6,3))
  r=ttk.Frame(options);r.pack(fill='x')
  self.brands=tk.Listbox(r,selectmode='extended',height=5,exportselection=False,font=('Segoe UI',10));self.brands.pack(side='left',fill='x',expand=True)
  scroll=ttk.Scrollbar(r,command=self.brands.yview);scroll.pack(side='left',fill='y');self.brands.configure(yscrollcommand=scroll.set)
  for b in sorted({p.brand for p in self.catalog.profiles.values() if p.kind=='filament'},key=str.lower):self.brands.insert('end',b)
  self.brands.selection_set(0,'end');self.brands.bind('<<ListboxSelect>>',lambda e:self.count())
  btns=ttk.Frame(r);btns.pack(side='left',padx=8)
  ttk.Button(btns,text='All brands',command=lambda:self.set_brands(True)).pack(fill='x')
  ttk.Button(btns,text='Clear brands',command=lambda:self.set_brands(False)).pack(fill='x',pady=3)
  self.total=tk.StringVar();ttk.Label(options,textvariable=self.total).pack(anchor='w',pady=3)
  self.verified=tk.BooleanVar(value=False);ttk.Checkbutton(options,text='I confirmed both pilot presets and settings in QIDI Studio; all others are experimental.',variable=self.verified).pack(anchor='w')
  actions=ttk.Frame(main);actions.pack(fill='x',pady=5)
  self.buttons=[]
  for txt,cmd in [('Install pilot',self.pilot),('Preview selected',self.preview),('Install selected',self.install),('Rollback / uninstall',self.rollback),('Open reports',self.open_reports)]:
   b=ttk.Button(actions,text=txt,command=cmd);b.pack(side='left',padx=3);self.buttons.append(b)
  self.logbox=tk.Text(main,height=10,wrap='word',font=('Consolas',10),background='#f4f7f5',relief='flat',state='disabled');self.logbox.pack(fill='both',expand=True,pady=(5,0))
  self.log('Ready. Detect the original MAX4 test folders, close QIDI Studio, then preview your selection.')
  self.count();self.root.after(0,self.startup_notice)
  root.protocol('WM_DELETE_WINDOW',self.close)
 def startup_notice(self):
  if self.notice(True):
   self.acknowledged=True;self.log('Experimental profile notice acknowledged.');self.detect()
  else:self.close()
 def notice(self,required=False,prefix=''):
  win=tk.Toplevel(self.root);win.title(TITLE);win.transient(self.root);win.resizable(False,False)
  body=ttk.Frame(win,padding=20);body.pack(fill='both',expand=True)
  ttk.Label(body,text='Important information',style='Title.TLabel').pack(anchor='w',pady=(0,10))
  ttk.Label(body,text=(prefix+'\n\n' if prefix else '')+NOTICE,wraplength=570,justify='left').pack(anchor='w')
  result=[False]
  buttons=ttk.Frame(body);buttons.pack(fill='x',pady=(16,0))
  def finish(accepted):
   result[0]=accepted;win.destroy()
  if required:ttk.Button(buttons,text='Cancel',command=lambda:finish(False)).pack(side='right',padx=6)
  b=ttk.Button(buttons,text='I understand',command=lambda:finish(True));b.pack(side='right');b.focus_set()
  win.protocol('WM_DELETE_WINDOW',lambda:finish(False))
  win.update_idletasks();win.geometry(f'+{self.root.winfo_rootx()+40}+{self.root.winfo_rooty()+30}')
  win.grab_set();self.root.wait_window(win)
  return result[0]
 def close_studio(self):
  if self.busy or not self.acknowledged:return False
  normal_approved=False
  def confirm(force,targets):
   nonlocal normal_approved
   listing='\n'.join(f'{n} (PID {p})' for n,p,_ in targets)
   text=('FORCE CLOSE may discard unsaved projects and interrupt monitoring/control of a print. '
         'Confirm all work is saved and no active print depends on QIDI Studio. Force close these processes?'
         if force else 'Save any open projects and ensure no active print depends on QIDI Studio. '
         'Request a normal close of these processes?')
   approved=messagebox.askyesno('Force close QIDI Studio?' if force else 'Close QIDI Studio?',text+'\n\n'+listing,parent=self.root,default='no')
   if not force:normal_approved=approved
   return approved
  try:
   result=diag.request_close(self.log,confirm)
   if result:return True
   if not normal_approved:return False
   # Force is separately offered; neither the close request nor cancellation grants force permission.
   if messagebox.askyesno('QIDI Studio still open','Have you saved all work and confirmed no active print depends on QIDI Studio? Review the optional force-close action?',parent=self.root,default='no'):
    return diag.request_close(self.log,confirm,force=True)
   return False
  except Exception as e:self.log('CLOSE ERROR: '+str(e));messagebox.showerror('Close QIDI Studio',str(e),parent=self.root);return False
 def close(self):
  if self.busy:messagebox.showwarning('Work in progress','Wait until the operation finishes.');return
  self.lock.close();self.root.destroy()
 def callback_error(self,typ,value,tb):
  self.log("CALLBACK ERROR: "+"".join(traceback.format_exception(typ,value,tb)))
  messagebox.showerror("Unexpected error",str(value),parent=self.root)
 def log(self,s):
  try:diag.diagnostic(s)
  except Exception as e:print("Diagnostic log unavailable:",e,file=sys.stderr)
  self.logbox.configure(state='normal');self.logbox.insert('end',str(s)+'\n');self.logbox.see('end');self.logbox.configure(state='disabled')
 def all_nozzles(self):
  for v in self.no.values():v.set(True)
  self.count()
 def set_brands(self,on):
  self.brands.selection_clear(0,'end')
  if on:self.brands.selection_set(0,'end')
  self.count()
 def selected(self):return self.catalog.select([n for n,v in self.no.items() if v.get()],[k for k,v in self.kind.items() if v.get()],[self.brands.get(i) for i in self.brands.curselection()])
 def count(self):
  p=self.selected();self.total.set(f'{len(p)} profiles selected  |  {sum(x.kind=="filament" for x in p)} filament + {sum(x.kind=="process" for x in p)} process')
 def browse(self,k):
  p=filedialog.askdirectory(title='Select the existing '+k+' folder')
  if p:self.paths[k].set(p)
 def detect(self):
  if self.busy:return
  self.log('Scanning QIDI AppData directories for existing test presets...')
  self.run(lambda log:core.discover(self.roots),self.detect_done)
 def detect_done(self,found):
  for k,paths in found.items():
   if len(paths)==1:self.paths[k].set(str(paths[0]));self.log('Found: '+str(paths[0]))
   elif not paths:self.paths[k].set('');self.log('No '+k+' match. Browse to the folder containing your KEN TEST pair.')
   else:self.paths[k].set('');self.log('Multiple '+k+' folders found. Use Browse to select the active one.');[self.log(str(p)) for p in paths]
 def dirs(self):return core.targets({k:v.get() for k,v in self.paths.items()},self.roots)
 def closed(self):
  if diag.studio_rows(diag.processes(self.log)):
   if not self.close_studio():raise RuntimeError('QIDI Studio remains open or close was cancelled; no profiles changed.')
  diag.closed(self.log)
 def run(self,fn,done):
  if self.busy:return
  self.busy=True
  for b in self.buttons:b.state(['disabled'])
  self.root.config(cursor='watch')
  def work():
   try:
    r=fn(lambda s:self.root.after(0,self.log,s));self.root.after(0,finish,r,None)
   except Exception as e:self.root.after(0,finish,None,traceback.format_exc())
  def finish(res,err):
   self.busy=False
   for b in self.buttons:b.state(['!disabled'])
   self.root.config(cursor='')
   if err:self.log('ERROR: '+err);messagebox.showerror('KEN installer',err)
   else:done(res)
  threading.Thread(target=work,daemon=True).start()
 def preview(self):
  if self.busy:return
  try:
   d=self.dirs();p=self.selected()
   if not p:raise ValueError('Select at least one profile.')
   result=core.plan(p,d)
   sums={s:sum(st==s for _,st in result) for s in ['new','identical','conflict']}
   self.log('PREVIEW: '+str(sums))
   for item,st in result:
    self.log(st.upper()+': '+item.name)
   messagebox.showinfo('Preview',f"{sums['new']} new, {sums['identical']} identical, {sums['conflict']} conflicts. Existing files will never be overwritten.")
  except Exception as e:messagebox.showerror('Preview',str(e))
 def pilot(self):self.start_install(self.catalog.pilot(),True)
 def install(self):
  self.log("Install selected clicked. Checking pilot confirmation.")
  if not self.verified.get():self.log("BLOCKED: pilot checkbox not checked.");messagebox.showwarning('Pilot required','Install and verify the pilot in QIDI Studio first. Then close Studio and check the confirmation box.');return
  self.start_install(self.selected(),False)
 def start_install(self,p,pilot):
  if self.busy or not self.acknowledged:return
  try:
   if not p:raise ValueError('No profiles selected.')
   d=self.dirs();self.log("Starting installation preflight...");self.closed()
   self.log("Destination folders validated.")
   if not messagebox.askyesno('Confirm local install',f'Install {len(p)} selected profiles? Existing files are skipped; user preset files are backed up first. QIDI Studio must remain closed.',parent=self.root):self.log('Cancelled at confirmation; no files changed.');return
   self.log("Confirmed. Starting backup and installation...")
   self.run(lambda log:diag.install_verified(self.catalog,p,d,self.roots,self.state,log),self.install_done)
  except Exception as e:self.log('INSTALL ERROR: '+traceback.format_exc());messagebox.showerror('Install',str(e),parent=self.root)
 def install_done(self,res):
  f,j=res;self.log('Report and backup: '+str(f))
  self.notice(False,f"Installation complete: {len(j['created'])//2} profiles added, {len(j['skipped'])} skipped. Existing profiles were not overwritten.")
 def open_reports(self):
  if self.busy:return
  if not self.state.exists():messagebox.showinfo('Reports','No transactions yet.');return
  os.startfile(str(self.state))
 def rollback(self):
  if self.busy or not self.acknowledged:return
  try:
   d=self.dirs();self.closed()
   if not self.state.exists():raise ValueError('No transaction records yet.')
   folder=filedialog.askdirectory(initialdir=self.state,title='Choose one installation transaction folder')
   if not folder:return
   f=core.normal(folder)
   if f.parent!=core.normal(self.state):raise ValueError('Choose a transaction inside this MAX4 installer Transactions folder.')
   j=__import__('json').loads(core.read_regular(f/'journal.json'))
   if j.get('targets')!={k:str(v) for k,v in d.items()}:raise ValueError('Transaction targets do not match selected user profile.')
   if not messagebox.askyesno('Confirm rollback','Remove only unchanged files recorded as created by this transaction? Modified files will be preserved.'):return
   self.run(lambda log:(diag.closed(log),core.rollback(self.catalog,f,self.roots,log))[1],lambda r:messagebox.showinfo('Rollback',f'{r[0]} files removed; {r[1]} modified profile pairs preserved.'))
  except Exception as e:messagebox.showerror('Rollback',str(e))
def main():
 if os.name!='nt':raise SystemExit('Windows only: run tests on other platforms.')
 if sys.version_info<(3,10):raise SystemExit('Python 3.10 or newer required.')
 root=tk.Tk()
 try:App(root)
 except Exception as e:messagebox.showerror('Startup failed',str(e));root.destroy();return
 root.mainloop()
if __name__=='__main__':main()
