import unittest


class Testjinfubrain(unittest.TestCase):
    def test_jinfubrain_has_modules(self):
        import pkgutil
        import jinfubrain
        unimported = ['canvas', 'datasets', 'testing', 'tests', 'setup',
                      'util', 'widgets']
        for _, name, __ in pkgutil.iter_modules(jinfubrain.__path__):
            if name not in unimported:
                self.assertIn(name, jinfubrain.__dict__)
