import unittest,tempfile,pathlib,json,shutil,os
import ken_core as c
P=pathlib.Path
HERE=P(__file__).resolve().parent
class CoreTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.cat=c.Catalog(HERE/c.PACKAGE)
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
  base=P(self.tmp.name);self.root=base/'AppData';self.user=self.root/'QIDIStudio'/'user'/'default';self.state=base/'state'
  self.dirs={k:self.user/k for k in c.KINDS}
  for k,p in self.dirs.items():
   p.mkdir(parents=True)
   n='KEN TEST '+k.upper()
   d={'name':n,'version':'2.7.2.73','from':'User','inherits':'Generic PLA @Qidi X-Max 4 0.4 nozzle' if k=='filament' else '0.20mm Standard @X-Max 4'}
   (p/(n+'.json')).write_text(json.dumps(d))
   (p/(n+'.info')).write_text('base_id = '+('QFSA90_26' if k=='filament' else 'GP004')+'\n')
   (p/'existing.json').write_bytes(b'keep me')
  self.roots=[self.root]
 def install(self,profiles,**kw):return c.install(self.cat,profiles,self.dirs,self.roots,self.state,**kw)
 def test_catalog(self):
  self.assertEqual(len(self.cat.profiles),519);self.assertEqual(len(self.cat.pilot()),2)
  self.assertEqual(len(self.cat.select(c.NOZZLES,c.KINDS,{p.brand for p in self.cat.profiles.values()})),519)
  self.assertEqual(len(self.cat.select(['0.4'],['filament'],{p.brand for p in self.cat.profiles.values()})),176)
 def test_detect(self):
  self.assertEqual(c.discover(self.roots),{k:[v] for k,v in self.dirs.items()})
 def test_wrong_version(self):
  p=self.dirs['filament']/'KEN TEST FILAMENT.json'
  d=json.loads(p.read_text());d['version']='other';p.write_text(json.dumps(d))
  with self.assertRaises(ValueError):self.install(self.cat.pilot())
 def test_wrong_location(self):
  with self.assertRaises(ValueError):c.validate_dir(self.dirs['filament'],'filament',[self.root/'OTHER'])
 def test_pilot_and_duplicate(self):
  folder,j=self.install(self.cat.pilot())
  self.assertEqual(len(j['created']),4)
  for k in c.KINDS:self.assertEqual((folder/'backup'/k/'existing.json').read_bytes(),b'keep me')
  f2,j2=self.install(self.cat.pilot());self.assertEqual(len(j2['created']),0);self.assertEqual(len(j2['skipped']),2)
  self.assertEqual(c.rollback(self.cat,f2,self.roots),(0,0))
  self.assertEqual(c.rollback(self.cat,folder,self.roots),(4,0))
  self.assertEqual(c.rollback(self.cat,folder,self.roots),(0,0))
 def test_conflict(self):
  p=self.cat.pilot()[0];n,b=p.files()[0];(self.dirs[p.kind]/n).write_bytes(b'custom')
  f,j=self.install([p]);self.assertEqual(j['skipped'][0]['reason'],'conflict')
  self.assertEqual((self.dirs[p.kind]/n).read_bytes(),b'custom')
  self.assertFalse((self.dirs[p.kind]/p.files()[1][0]).exists())
 def test_modified_rollback(self):
  p=self.cat.pilot()[0];f,j=self.install([p]);n,b=p.files()[0];(self.dirs[p.kind]/n).write_bytes(b'changed')
  self.assertEqual(c.rollback(self.cat,f,self.roots),(0,1))
  self.assertTrue((self.dirs[p.kind]/p.files()[1][0]).exists())
 def test_failure_rollback(self):
  n=0
  def writer(p,b):
   nonlocal n;n+=1
   if n==2:raise OSError('Simulated disk error')
   c.create_file(p,b)
  with self.assertRaises(OSError):self.install(self.cat.pilot(),writer=writer)
  for p in self.cat.pilot():
   for n,b in p.files():self.assertFalse((self.dirs[p.kind]/n).exists())
 def test_full_install_rollback(self):
  f,j=self.install(list(self.cat.profiles.values()));self.assertEqual(len(j['created']),1038)
  for p in self.cat.profiles.values():
   for n,b in p.files():self.assertEqual((self.dirs[p.kind]/n).read_bytes(),b)
  self.assertEqual(c.rollback(self.cat,f,self.roots),(1038,0))
  for k in c.KINDS:self.assertEqual((self.dirs[k]/'existing.json').read_bytes(),b'keep me')
 def test_corrupt_zip(self):
  p=Path(self.tmp.name)/'bad.zip';p.write_bytes(b'corrupt')
  with self.assertRaises(ValueError):c.Catalog(p)
 def test_link_conflict(self):
  p=self.cat.pilot()[0];n,_=p.files()[0];dest=self.dirs[p.kind]/n;dest.symlink_to(self.dirs[p.kind]/'existing.json')
  self.assertEqual(c.plan([p],self.dirs)[0][1],'conflict')
  with self.assertRaises(ValueError):self.install([p])
Path=P
if __name__=='__main__':unittest.main(verbosity=2)
