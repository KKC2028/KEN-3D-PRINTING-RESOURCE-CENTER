import unittest,os,subprocess
from unittest.mock import patch
import ken_diagnostics as d
from ken_notice import NOTICE
class ProcessCloseTests(unittest.TestCase):
 def setUp(self):
  self.rows=[('python.exe',os.getpid(),1),('qidi-studio.exe',1200,1),('qidi-studio.exe',1300,2),('notepad.exe',1400,1),('other-qidi-studio.exe',1500,1)]
 def test_targets_only_known_same_session(self):
  self.assertEqual(d.close_targets(self.rows,os.getpid()),[('qidi-studio.exe',1200,1)])
 def test_cancel_never_kills(self):
  with patch.object(d,'processes',return_value=self.rows),patch.object(d,'_windows_tool') as cmd:
   self.assertFalse(d.request_close(lambda s:None,lambda force,targets:False))
   cmd.assert_not_called()
 def test_normal_close_no_force_no_tree(self):
  rows=self.rows[:2]
  with patch.object(d,'processes',side_effect=[rows,rows,rows[:1]]),patch.object(d,'_windows_tool',return_value=subprocess.CompletedProcess([],0,'ok','')) as cmd:
   self.assertTrue(d.request_close(lambda s:None,lambda force,targets:not force))
   cmd.assert_called_once_with('taskkill.exe',['/PID','1200','/FI','IMAGENAME eq qidi-studio.exe'])
 def test_force_requires_separate_confirmation(self):
  rows=self.rows[:2]
  with patch.object(d,'processes',side_effect=[rows,rows,rows[:1]]),patch.object(d,'_windows_tool',return_value=subprocess.CompletedProcess([],0,'ok','')) as cmd:
   self.assertTrue(d.request_close(lambda s:None,lambda force,targets:force,force=True))
   cmd.assert_called_once_with('taskkill.exe',['/PID','1200','/FI','IMAGENAME eq qidi-studio.exe','/F'])
 def test_changed_pid_never_killed(self):
  rows=self.rows[:2];other=[rows[0],('notepad.exe',1200,1)]
  with patch.object(d,'processes',side_effect=[rows,other,other]),patch.object(d,'_windows_tool') as cmd:
   self.assertTrue(d.request_close(lambda s:None,lambda force,targets:True))
   cmd.assert_not_called()
 def test_cross_session_remains_blocked(self):
  rows=[self.rows[0],self.rows[2]]
  with patch.object(d,'processes',return_value=rows),patch.object(d,'_windows_tool') as cmd:
   with self.assertRaises(RuntimeError):d.request_close(lambda s:None,lambda force,targets:True)
   cmd.assert_not_called()
 def test_notice(self):
  for term in ('EXPERIMENTAL','User presets > Custom','X-Max 4','PLUS 5','Always double-check'):
   self.assertIn(term,NOTICE)
if __name__=='__main__':unittest.main()
