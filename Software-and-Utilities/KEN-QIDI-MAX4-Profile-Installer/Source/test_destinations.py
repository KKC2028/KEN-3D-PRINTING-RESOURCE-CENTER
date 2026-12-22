import unittest,shutil,json
from test_core import CoreTests
import ken_core as c

class DestinationTests(CoreTests):
 def test_real_plus5_backup_duplicates_ignored(self):
  for app in ('KEN QIDI PLUS5 Profile Installer','KEN QIDI MAX4 Profile Installer'):
   for txn in ('20261222-162834','20261222-164151'):
    target=self.root/app/'Transactions'/txn/'backup'
    shutil.copytree(self.user,target)
  self.assertEqual(c.discover(self.roots),{k:[v] for k,v in self.dirs.items()})
 def test_manual_backup_rejected(self):
  target=self.root/'KEN QIDI PLUS5 Profile Installer'/'Transactions'/'txn'/'backup'
  shutil.copytree(self.user,target)
  for k in c.KINDS:
   with self.assertRaises(ValueError): c.validate_dir(target/k,k,self.roots)
 def test_nested_and_system_rejected(self):
  for target in (self.root/'QIDIStudio'/'system'/'default',self.root/'QIDIStudio'/'user'/'backup',self.user/'backup'):
   shutil.copytree(self.user,target,ignore=shutil.ignore_patterns('backup')) if not target.is_relative_to(self.user) else None
   if target.is_relative_to(self.user):
    for k in c.KINDS:shutil.copytree(self.dirs[k],target/k)
   for k in c.KINDS:
    with self.assertRaises(ValueError):c.validate_dir(target/k,k,self.roots)
  self.assertEqual(c.discover(self.roots),{k:[v] for k,v in self.dirs.items()})
 def test_two_live_profiles_preserved_as_ambiguous(self):
  alt=self.user.parent/'another';shutil.copytree(self.user,alt)
  result=c.discover(self.roots)
  for k in c.KINDS:self.assertEqual(set(result[k]),{self.dirs[k],alt/k})
  with self.assertRaises(ValueError):c.targets({'filament':self.dirs['filament'],'process':alt/'process'},self.roots)
 def test_wrong_printer_markers_rejected(self):
  p=self.dirs['filament']/'KEN TEST FILAMENT.json';d=json.loads(p.read_text());d['inherits']='Generic PLA @Qidi X-Plus 5 0.4 nozzle';p.write_text(json.dumps(d))
  self.assertEqual(c.discover(self.roots)['filament'],[])
