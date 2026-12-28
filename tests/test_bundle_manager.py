import unittest
import bundle_manager

class TestBundleManager(unittest.TestCase):
    def test_manifest_and_discovery(self):
        m = bundle_manager.build_tool_manifest()
        self.assertEqual(m['schema_version'], 'forge-tool-1.0')
        mods = bundle_manager.discover_modules(bundle_manager.REPO_ROOT.parent)
        self.assertTrue(any(x['id'] == 'devforge' for x in mods))
        profs = bundle_manager.discover_profiles(bundle_manager.REPO_ROOT.parent)
        self.assertTrue(len(profs) >= 1)

if __name__ == '__main__':
    unittest.main()
