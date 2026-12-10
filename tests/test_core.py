import tempfile,unittest
from pathlib import Path
from src.core import connect,add_document,search,build_draft,validate,approve,word_bytes,extract
class TestCore(unittest.TestCase):
 def setUp(self):
  self.temp=tempfile.TemporaryDirectory();self.con=connect(Path(self.temp.name)/'db.sqlite')
  self.id=add_document(self.con,'Headlight CAN module','Headlight lighting CAN fault sensor commands','sample.md')
 def tearDown(self):self.con.close();self.temp.cleanup()
 def test_search(self):self.assertEqual(search(self.con,'headlight CAN')[0]['id'],self.id)
 def test_no_evidence(self):
  with self.assertRaises(ValueError):build_draft('headlight',[])
 def test_review_gate(self):
  d=build_draft('Control headlight CAN faults',[dict(search(self.con,'headlight')[0])]);self.assertEqual(validate(d,{self.id}),[])
  self.assertFalse(d['approved'])
  with self.assertRaises(ValueError):approve(d,'',{self.id})
  approve(d,'Test Reviewer',{self.id});self.assertTrue(d['approved']);self.assertTrue(word_bytes(d).startswith(b'PK'))
 def test_unknown_reference(self):
  d=build_draft('headlight',[dict(search(self.con,'headlight')[0])]);self.assertTrue(validate(d,set()))
 def test_text_extraction(self):self.assertEqual(extract('a.txt',b'hello'),'hello')
 def test_unsupported_file(self):
  with self.assertRaises(ValueError):extract('a.exe',b'x')
if __name__=='__main__':unittest.main()
