from pathlib import Path
import unittest
class BriefTests(unittest.TestCase):
 def test_brief_has_question_findings_and_limitations(self):
  s=Path('research_brief.md').read_text().lower()
  for term in ['research question','findings','implications','not a countrywide empirical assessment']:
   self.assertIn(term,s)
if __name__=='__main__': unittest.main()
