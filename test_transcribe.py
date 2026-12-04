import unittest
from unittest.mock import patch, Mock
import transcribe

class TestPodcast(unittest.TestCase):
 def test_disallow_non_apple(self):
  with self.assertRaises(ValueError):transcribe.episode('https://example.com/id1?i=2')
 def test_lookup(self):
  fake=Mock()
  fake.json.return_value={'results':[{'trackId':42,'trackName':'Target','episodeUrl':'https://example.com/audio.mp3'}]}
  with patch('transcribe.requests.get',return_value=fake):
   x=transcribe.episode('https://podcasts.apple.com/no/podcast/test/id1?i=42')
   self.assertEqual(x['trackName'],'Target')
if __name__=='__main__':unittest.main()
