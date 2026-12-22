"""KEN QIDI MAX4 Profile Installer v1.0.1 - Windows GUI, Python 3.10+."""
import os, sys, csv, io, subprocess, threading, traceback
from pathlib import Path
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import ken_core as core

HERE=Path(__file__).resolve().parent
class App:
 def __init__(self,root):
  self.root=root; root.title('KEN QIDI MAX4 | Profile Installer v1.0.1');root.geometry('900x720');root.minsize(740,620)
  self.catalog=core.Catalog(HERE/core.PACKAGE);self.roots=core.app_roots()
  self.state=core.normal(Path(os.environ['LOCALAPPDATA'])/'KEN QIDI MAX4 Profile Installer'/'Transactions')
  # OS-released lock prevents simultaneous installer sessions, even after crashes.
  import msvcrt
  self.state.parent.mkdir(parents=True,exist_ok=True)
  self.lock=core.normal(self.state.parent/'installer.lock').open('a+b')
  self.lock.seek(0,2)
  if self.lock.tell()==0:self.lock.write(b'0');self.lock.flush()
  self.lock.seek(0)
  try:msvcrt.locking(self.lock.fileno(),msvcrt.LK_NBLCK,1)
  except OSError:raise RuntimeError('Another KEN installer is already running.')
  self.busy=False
  style=ttk.Style();style.theme_use('clam');style.configure('TButton',padding=7);style.configure('Title.TLabel',font=('Segoe UI',19,'bold'),foreground='#163f36');style.configure('TLabel',font=('Segoe UI',10));style.configure('TLabelframe.Label',font=('Segoe UI',10,'bold'))
  main=ttk.Frame(root,padding=16);main.pack(fill='both',expand=True)
  ttk.Label(main,text='KEN QIDI MAX4 Profile Installer',style='Title.TLabel').pack(anchor='w')
  ttk.Label(main,text='QIDI Studio 02.07.02.73  |  519 profiles  |  Local-only, no administrator required').pack(anchor='w',pady=(2,10))
  target=ttk.LabelFrame(main,text='1. Existing user preset folders',padding=8);target.pack(fill='x')
  self.paths={k:tk.StringVar() for k in core.KINDS}
  for k in core.KINDS:
   r=ttk.Frame(target);r.pack(fill='x',pady=2);ttk.Label(r,text=k.title(),width=10).pack(side='left');ttk.Entry(r,textvariable=self.paths[k]).pack(side='left',fill='x',expand=True);ttk.Button(r,text='Browse',command=lambda k=k:self.browse(k)).pack(side='left',padx=4)
  ttk.Button(target,text='Detect KEN TEST folders',command=self.detect).pack(anchor='w',pady=3)
  options=ttk.LabelFrame(main,text='2. Select profiles',padding=8);options.pack(fill='x',pady=6)
  r=ttk.Frame(options);r.pack(fill='x');ttk.Label(r,text='Nozzle:').pack(side='left')
  self.no={n:tk.BooleanVar(value=n=='0.4') for n in core.NOZZLES}
  for n,v in self.no.items():ttk.Checkbutton(r,text=n+' mm',variable=v,command=self.count).pack(side='left',padx=8)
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
  self.verified=tk.BooleanVar(value=False);ttk.Checkbutton(options,text='I confirmed both pilot presets appear correctly in QIDI Studio.',variable=self.verified).pack(anchor='w')
  actions=ttk.Frame(main);actions.pack(fill='x',pady=5)
  self.buttons=[]
  for txt,cmd in [('Install pilot',self.pilot),('Preview selected',self.preview),('Install selected',self.install),('Rollback / uninstall',self.rollback),('Open reports',self.open_reports)]:
   b=ttk.Button(actions,text=txt,command=cmd);b.pack(side='left',padx=3);self.buttons.append(b)
  self.logbox=tk.Text(main,height=10,wrap='word',font=('Consolas',10),background='#f4f7f5',relief='flat',state='disabled');self.logbox.pack(fill='both',expand=True,pady=(5,0))
  self.log('Ready. Detect your test folders, close QIDI Studio, then install the pilot first.')
  self.count();self.root.after(200,self.detect)
  root.protocol('WM_DELETE_WINDOW',self.close)
 def close(self):
  if self.busy:messagebox.showwarning('Work in progress','Wait until the operation finishes.');return
  self.lock.close();self.root.destroy()
 def log(self,s):
  self.logbox.configure(state='normal');self.logbox.insert('end',str(s)+'\n');self.logbox.see('end');self.logbox.configure(state='disabled')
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
   elif not paths:self.log('No '+k+' match. Browse to the folder containing your KEN TEST pair.')
   else:self.log('Multiple '+k+' folders found. Use Browse to select the active one.');[self.log(str(p)) for p in paths]
 def dirs(self):return core.targets({k:v.get() for k,v in self.paths.items()},self.roots)
 def closed(self):
  if os.name!='nt':raise RuntimeError('This installer is intended for Windows.')
  result=subprocess.run(['tasklist','/FO','CSV','/NH'],capture_output=True,text=True,errors='replace',timeout=20,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0),check=True)
  names=[r[0] for r in csv.reader(io.StringIO(result.stdout)) if r]
  if not names or not any(n.lower().endswith('.exe') for n in names):raise RuntimeError('Could not verify running Windows processes.')
  if any('qidi' in n.lower() and 'studio' in n.lower() for n in names):raise RuntimeError('Close QIDI Studio completely before making changes.')
 def run(self,fn,done):
  if self.busy:return
  self.busy=True
  for b in self.buttons:b.state(['disabled'])
  self.root.config(cursor='watch')
  def work():
   try:
    r=fn(lambda s:self.root.after(0,self.log,s));self.root.after(0,finish,r,None)
   except Exception as e:self.root.after(0,finish,None,str(e))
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
    if st=='conflict':self.log('CONFLICT (will skip): '+item.name)
   messagebox.showinfo('Preview',f"{sums['new']} new, {sums['identical']} identical, {sums['conflict']} conflicts. Existing files will never be overwritten.")
  except Exception as e:messagebox.showerror('Preview',str(e))
 def pilot(self):self.start_install(self.catalog.pilot(),True)
 def install(self):
  if not self.verified.get():messagebox.showwarning('Pilot required','Install and verify the pilot in QIDI Studio first. Then close Studio and check the confirmation box.');return
  self.start_install(self.selected(),False)
 def start_install(self,p,pilot):
  if self.busy:return
  try:
   self.closed();d=self.dirs()
   if not p:raise ValueError('No profiles selected.')
   if not messagebox.askyesno('Confirm local install',f'Install {len(p)} selected profiles? Existing files are skipped; user preset files are backed up first. QIDI Studio must remain closed.'):return
   self.run(lambda log:core.install(self.catalog,p,d,self.roots,self.state,log),self.install_done)
  except Exception as e:messagebox.showerror('Install',str(e))
 def install_done(self,res):
  f,j=res;self.log('Report and backup: '+str(f))
  messagebox.showinfo('Install complete',f"{len(j['created'])//2} profiles added, {len(j['skipped'])} skipped. Open QIDI Studio and verify visibility. No print has been started.")
 def open_reports(self):
  if self.busy:return
  if not self.state.exists():messagebox.showinfo('Reports','No transactions yet.');return
  os.startfile(str(self.state))
 def rollback(self):
  if self.busy:return
  try:
   self.closed();d=self.dirs()
   if not self.state.exists():raise ValueError('No transaction records yet.')
   folder=filedialog.askdirectory(initialdir=self.state,title='Choose one installation transaction folder')
   if not folder:return
   f=core.normal(folder)
   if f.parent!=core.normal(self.state):raise ValueError('Choose a transaction inside the installer Transactions folder.')
   if not messagebox.askyesno('Confirm rollback','Remove only unchanged files recorded as created by this transaction? Modified files will be preserved.'):return
   self.run(lambda log:core.rollback(self.catalog,f,self.roots,log),lambda r:messagebox.showinfo('Rollback',f'{r[0]} files removed; {r[1]} modified profile pairs preserved.'))
  except Exception as e:messagebox.showerror('Rollback',str(e))
def main():
 if os.name!='nt':raise SystemExit('Windows only: run tests on other platforms.')
 root=tk.Tk()
 try:App(root)
 except Exception as e:messagebox.showerror('Startup failed',str(e));root.destroy();return
 root.mainloop()
if __name__=='__main__':main()
