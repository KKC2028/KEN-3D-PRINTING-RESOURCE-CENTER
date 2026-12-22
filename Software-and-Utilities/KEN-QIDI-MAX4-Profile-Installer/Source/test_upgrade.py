import unittest
from unittest.mock import Mock,patch
import ken_core as core
import ken_diagnostics as diag
import ken_console as console
import ken_installer as gui
from test_core import CoreTests

class UpgradeTests(unittest.TestCase):
 def setUp(self):
  self.app=gui.App.__new__(gui.App)
  self.app.busy=False;self.app.acknowledged=False
  self.app.log=Mock();self.app.detect=Mock();self.app.close=Mock()
 def test_startup_accept(self):
  self.app.notice=Mock(return_value=True)
  self.app.startup_notice()
  self.assertTrue(self.app.acknowledged);self.app.detect.assert_called_once()
 def test_startup_cancel(self):
  self.app.notice=Mock(return_value=False)
  self.app.startup_notice()
  self.assertFalse(self.app.acknowledged);self.app.close.assert_called_once();self.app.detect.assert_not_called()
 def test_unacknowledged_no_install_rollback_or_close(self):
  with patch.object(diag,'request_close') as process,patch.object(core,'install') as install,patch.object(core,'rollback') as rollback:
   self.app.start_install([],True);self.app.rollback();self.assertFalse(self.app.close_studio())
   process.assert_not_called();install.assert_not_called();rollback.assert_not_called()
 def test_no_force_offer_on_normal_decline(self):
  self.app.acknowledged=True;self.app.root=Mock()
  def reject(log,confirm,force=False):
   self.assertFalse(force)
   self.assertFalse(confirm(False,[('qidi-studio.exe',123,1)]))
   return False
  with patch.object(diag,'request_close',side_effect=reject) as req,patch.object(gui.messagebox,'askyesno',return_value=False) as confirm:
   self.assertFalse(self.app.close_studio());req.assert_called_once();confirm.assert_called_once()

class ConsoleTests(CoreTests):
 # Reuse fixture but test only these new paths, not inherited tests a second time.
 def test_preview_no_write(self):
  log=Mock();check=Mock();confirm=Mock()
  self.assertIsNone(console.execute(self.cat,self.roots,self.state,['0.4'],False,confirm=confirm,check=check,log=log))
  self.assertFalse(self.state.exists());check.assert_not_called();confirm.assert_not_called()
 def test_pilot_confirmation_cancel(self):
  self.assertIsNone(console.execute(self.cat,self.roots,self.state,['0.4'],True,confirm=lambda p:'NO',check=Mock(),log=Mock()))
  self.assertFalse(self.state.exists())
 def test_pilot_install_verified_and_rollback(self):
  folder,j=console.execute(self.cat,self.roots,self.state,['0.4'],True,confirm=lambda p:'INSTALL',check=Mock(),log=Mock(),pilot=True)
  self.assertEqual(len(j['created']),4)
  self.assertEqual(core.rollback(self.cat,folder,self.roots),(4,0))
 def test_check_blocks_before_mutating(self):
  with self.assertRaises(RuntimeError):
   diag.install_verified(self.cat,self.cat.pilot(),self.dirs,self.roots,self.state,Mock(),check=Mock(side_effect=RuntimeError('Studio open')))
  self.assertFalse(self.state.exists())
 def test_plus5_marker_rejected(self):
  import json
  p=self.dirs['filament']/'KEN TEST FILAMENT.json'
  d=json.loads(p.read_text());d['inherits']='Generic PLA @Qidi X-Plus 5 0.4 nozzle';p.write_text(json.dumps(d))
  with self.assertRaises(ValueError):core.targets(self.dirs,self.roots)
