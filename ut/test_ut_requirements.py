import os
import unittest

from src.medver_pytest import services
from src.medver_pytest.cfg import Cfg
from src.medver_pytest.requirements import Requirements
from tools.xplat_utils.utils_logger import UtilsLogger as logger
from ut.mocks.mock_logger import MockLogger


# -------------------
class TestUtRequirements(unittest.TestCase):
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

    # -------------------
    def test_requirements_fast_load(self):
        services.logger.ut_clear()
        services.cfg = Cfg()
        services.cfg.cli_set('cfg_path', os.path.join('ut', 'cfg0.json'))
        services.cfg.init(report_mode=True)

        self.assertEqual('ut/srs0.json', services.cfg.reqmt_json_path)
        rqmts = Requirements()
        j = rqmts.fast_load()
        self.assertEqual(1, len(j))
        self.assertIn('MOCK-001', j.keys())

    # -------------------
    def test_requirements_fast_load_none(self):
        services.logger.ut_clear()
        services.cfg = Cfg()
        services.cfg.cli_set('cfg_path', os.path.join('ut', 'cfg0.json'))
        services.cfg.init(report_mode=True)

        services.cfg.reqmt_json_path = None
        rqmts = Requirements()
        j = rqmts.fast_load()
        self.assertEqual(0, len(j))

    # -------------------
    def test_requirements_fast_load_notexists(self):
        services.logger.ut_clear()
        services.cfg = Cfg()
        services.cfg.cli_set('cfg_path', os.path.join('ut', 'cfg0.json'))
        services.cfg.init(report_mode=True)

        services.cfg.reqmt_json_path = os.path.join('ut', 'invalid_srs.json')
        rqmts = Requirements()
        j = rqmts.fast_load()
        self.assertEqual(0, len(j))

    # -------------------
    def test_requirements_load(self):
        services.logger.ut_clear()
        services.cfg = Cfg()
        services.cfg.cli_set('cfg_path', os.path.join('ut', 'cfg0.json'))
        services.cfg.init(report_mode=True)

        self.assertEqual('ut/srs0.json', services.cfg.reqmt_json_path)
        rqmts = Requirements()
        rqmts.load()
        self.assertEqual(1, rqmts.total)
        self.assertEqual(1, rqmts.total_automated)
        self.assertEqual(1, rqmts.total_manual)
        self.assertEqual(1, rqmts.total_both)
        self.assertTrue(rqmts.is_valid('MOCK-001'))

        self.assertFalse(rqmts.is_valid('MOCK-002'))
        rqmts.add_reqid('MOCK-002')
        self.assertTrue(rqmts.is_valid('MOCK-002'))

    # -------------------
    def test_requirements_load_none(self):
        services.logger.ut_clear()
        services.cfg = Cfg()
        services.cfg.cli_set('cfg_path', os.path.join('ut', 'cfg0.json'))
        services.cfg.init(report_mode=True)

        services.cfg.reqmt_json_path = None
        rqmts = Requirements()
        rqmts.load()
        self.assertFalse(rqmts.is_found)
        self.assertEqual(0, rqmts.total)

    # -------------------
    def test_requirements_load_notexists(self):
        services.logger.ut_clear()
        services.cfg = Cfg()
        services.cfg.cli_set('cfg_path', os.path.join('ut', 'cfg0.json'))
        services.cfg.init(report_mode=True)

        services.cfg.reqmt_json_path = os.path.join('ut', 'invalid_srs.json')
        rqmts = Requirements()
        rqmts.load()
        self.assertFalse(rqmts.is_found)
        self.assertEqual(0, rqmts.total)

    # -------------------
    def test_requirements_load_invalid_tester(self):
        services.logger.ut_clear()
        services.cfg = Cfg()
        services.cfg.cli_set('cfg_path', os.path.join('ut', 'cfg0.json'))
        services.cfg.cli_set('iuvmode', True)
        services.cfg.init(report_mode=True)

        services.cfg.reqmt_json_path = os.path.join('ut', 'srs1.json')
        rqmts = Requirements()
        rqmts.load()
        self.assertTrue(rqmts.is_found)
        self.assertEqual(0, rqmts.total)

        self.assertEqual(2, len(services.logger.lines))
        self.assertEqual('err:MOCK-999: found invalid "tester" value "bad_tester"', services.logger.lines[0])
        self.assertEqual(f'err:abort called: invalid {services.cfg.reqmt_json_path}', services.logger.lines[1])

    # -------------------
    def test_requirements_bad_add_reqid(self):
        services.logger.ut_clear()
        services.cfg = Cfg()
        services.cfg.cli_set('cfg_path', os.path.join('ut', 'cfg0.json'))
        services.cfg.init(report_mode=True)

        services.cfg.reqmt_json_path = None
        rqmts = Requirements()
        rqmts.load()
        self.assertFalse(rqmts.is_found)

        rqmts.add_reqid('MOCK-001')
        self.assertTrue(rqmts.is_valid('MOCK-001'))

        # reqmt is added, but it is not counted as part of the statistics
        self.assertTrue(rqmts.is_valid('MOCK-001'))
        self.assertEqual(0, rqmts.total)
