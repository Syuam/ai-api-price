from price import read,compare,Decimal
import unittest

class Tests(unittest.TestCase):
    def test_total(self):
        self.assertEqual(list(compare(read('example.json'),'demo',[100000,20000,20000]))[0][1],Decimal('0.03618'))

    def test_missing(self):
        models=read('example.json')
        del models[0]['offers'][0]['cacheRead']
        self.assertFalse(list(compare(models,'demo',[1,1,1])))
        self.assertTrue(list(compare(models,'demo',[1,0,1])))

    def test_negative(self):
        with self.assertRaises(ValueError):
            list(compare([], 'demo', [-1,0,0]))
