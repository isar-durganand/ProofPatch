import json
from pathlib import Path
import sys
import unittest
from tempfile import TemporaryDirectory
import subprocess

root = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from delivery import authorize, proposal, review_id


class ReviewTests(unittest.TestCase):
    def setUp(self):
        ev = root/'evidence'
        self.data = json.loads((ev/'repair.json').read_bytes())
        self.source = (root/'checkout.js').read_text()
        self.raw = (ev/'replay.json').read_bytes()
        self.diff = (ev/'checkout.patch').read_bytes()
        self.inputs = [self.data,self.source,self.raw,self.diff]
        self.before,self.after,self.delta = proposal(*self.inputs,(root/'release.js').read_text())
        self.base = 'a'*40
        self.key = review_id(self.base,self.delta)

    def test_approval_binds_diff_and_base(self):
        authorize(self.key,self.base,self.delta,self.before,self.before)
        for key,base,delta in [('',self.base,self.delta),('approve',self.base,self.delta),
                               (self.key,'b'*40,self.delta),(self.key,self.base,self.delta+' ')]:
            with self.assertRaises(ValueError):
                authorize(key,base,delta,self.before,self.before)

    def test_duplicate_and_drift(self):
        with self.assertRaises(ValueError):
            authorize(self.key,self.base,self.delta,self.after,self.before)
        with self.assertRaises(ValueError):
            proposal(*self.inputs,self.before+'// edited')

    def test_clean_clone_line_endings(self):
        lf = self.raw.replace(b'\r\n',b'\n')
        for raw in (lf,lf.replace(b'\n',b'\r\n')):
            self.assertEqual(proposal(self.data,self.source,raw,self.diff,self.before)[2],self.delta)

    def test_invalid_evidence(self):
        for position,extra in [(1,' '),(2,b' '),(3,b' ')]:
            args = self.inputs[:]
            args[position] += extra
            with self.assertRaises(ValueError):
                proposal(*args,self.before)
        self.data['verdict']='Rejected'
        with self.assertRaises(ValueError):
            proposal(*self.inputs,self.before)

    def test_publish_rehearsal(self):
        # Exercise Git staging and the branch diff without any remote, actor or API.
        with TemporaryDirectory() as folder:
            def git(*args,stdin=None):
                return subprocess.check_output(['git','-c','user.name=Test','-c','user.email=test@example.invalid',
                    '-c','commit.gpgsign=false','-c','core.autocrlf=false',*args],cwd=folder,input=stdin).decode().strip()
            git('init','--quiet','-b','main')
            target = Path(folder)/'release.js'
            target.write_bytes(self.before.encode())
            git('add','release.js')
            git('commit','--quiet','-m','fixture')
            base = git('rev-parse','HEAD')
            git('switch','--quiet','-c','proofpatch/pp-001-'+base)
            git('apply','--index','-',stdin=self.delta.encode())
            self.assertEqual(git('diff','--cached','--name-only'),'release.js')
            git('commit','--quiet','-m','local rehearsal')
            self.assertEqual(git('diff','--name-only',base+'...HEAD'),'release.js')
            self.assertEqual(target.read_text(),self.after)
            self.assertEqual(git('show','main:release.js'),self.before.strip())


if __name__=='__main__':
    unittest.main(verbosity=2)
