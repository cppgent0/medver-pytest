import sys
import unittest

from src.medver_pytest import services
from src.medver_pytest.cfg import Cfg
from src.medver_pytest.cli import Cli
from tools.xplat_utils.utils_logger import UtilsLogger as logger
from ut.mocks.mock_logger import MockLogger


# -------------------
class TestUtCli(unittest.TestCase):

    # --------------------
    @classmethod
    def setUpClass(cls):
        pass

    # -------------------
    def setUp(self):
        logger.line('')
        services.logger = MockLogger()

    # -------------------
    def tearDown(self):
        pass

    # --------------------
    @classmethod
    def tearDownClass(cls):
        pass

    class MockParser:
        def __init__(self):
            self.args = []

        def addoption(self, arg, action='notset', dest='notset', default='notset'):
            self.args.append([arg, action, dest, default])

    # -------------------
    def test_cli_addoption(self):
        services.logger.ut_clear()
        parser = self.MockParser()
        cli = Cli()
        cli.addoption(parser)

        self.assertEqual(4, len(parser.args))
        self.assertEqual(['--iuvmode', 'store_true', 'iuvmode', 'none'], parser.args[0])
        self.assertEqual(['--cfg_path', 'store', 'cfg_path', 'none'], parser.args[1])
        self.assertEqual(['--test_run_type', 'store', 'test_run_type', 'none'], parser.args[2])
        self.assertEqual(['--test_run_id', 'store', 'test_run_id', 'none'], parser.args[3])

    # -------------------
    def test_cli_parse_all(self):
        sys.argv = [
            'ut',
            '--iuvmode',
            '--cfg_path=ut.json',
            '--test_run_type=dev',
            '--test_run_id=22',
        ]
        cli = Cli()
        cli.parse()
        self.assertEqual(cli.iuvmode, True)
        self.assertEqual(cli.cfg_path, 'ut.json')
        self.assertEqual(cli.test_run_type, 'dev')
        self.assertEqual(cli.test_run_id, '22')

    # -------------------
    def test_cli_parse_missing(self):
        sys.argv = [
            'ut',
        ]
        cli = Cli()
        cli.parse()
        self.assertEqual(cli.iuvmode, 'none')
        self.assertEqual(cli.cfg_path, 'none')
        self.assertEqual(cli.test_run_type, 'none')
        self.assertEqual(cli.test_run_id, 'none')

    # -------------------
    def test_cli_parse_services(self):
        sys.argv = [
            'ut',
            '--iuvmode',
            '--cfg_path=ut.json',
            '--test_run_type=formal',
            '--test_run_id=23',
        ]
        cli = Cli()
        cli.parse()

        services.cfg = Cfg()

        self.assertEqual(services.cfg.iuvmode, False)
        self.assertIsNone(services.cfg.cfg_path)
        self.assertEqual(services.cfg.test_run_type, 'dev')
        self.assertEqual(services.cfg.test_run_id, 'dev-001')

        cli.save()
        self.assertEqual(services.cfg.iuvmode, True)
        self.assertEqual(services.cfg.cfg_path, 'ut.json')
        self.assertEqual(services.cfg.test_run_type, 'dev')  # no change
        self.assertEqual(services.cfg.test_run_id, 'dev-001')  # no change

        cli.override()
        self.assertEqual(services.cfg.iuvmode, True)
        self.assertEqual(services.cfg.cfg_path, 'ut.json')
        self.assertEqual(services.cfg.test_run_type, 'formal')
        self.assertEqual(services.cfg.test_run_id, '23')
