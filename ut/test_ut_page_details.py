import os
import unittest

from src.medver_pytest import services
from src.medver_pytest.cfg import Cfg
from tools.xplat_utils.utils_logger import UtilsLogger as logger
from ut.mocks.mock_iuv import MockIuv
from ut.mocks.mock_logger import MockLogger


# -------------------
class TestUtPageDetails(unittest.TestCase):

    # --------------------
    @classmethod
    def setUpClass(cls):
        pass

    # -------------------
    def setUp(self):
        logger.line('')
        services.logger = MockLogger()
        services.cfg.iuvmode = True
        services.harness.iuv = MockIuv()

    # -------------------
    def tearDown(self):
        pass

    # --------------------
    @classmethod
    def tearDownClass(cls):
        pass

    # -------------------
    def test_page_details_cfg0(self):
        services.logger.ut_clear()
        cfg = Cfg()
        cfg.cli_set('cfg_path', os.path.join('ut', 'cfg0.json'))
        cfg.init(report_mode=True)

        self._check(cfg, 'orientation', 'landscape')
        self._check(cfg, 'page_size', 'letter')
        self._check_hf(cfg, 'header', 'left', 'cfg0_hdr_left_val')
        self._check_hf(cfg, 'header', 'middle', 'cfg0_hdr_middle_val')
        self._check_hf(cfg, 'header', 'right', 'cfg0_hdr_right_val')
        self._check_hf(cfg, 'footer', 'left', 'cfg0_ftr_left_val')
        self._check_hf(cfg, 'footer', 'middle', 'cfg0_ftr_middle_val')
        self._check_hf(cfg, 'footer', 'right', 'cfg0_ftr_right_val')

    # -------------------
    def test_page_details_cfg1(self):
        services.logger.ut_clear()
        cfg = Cfg()
        cfg.cli_set('cfg_path', os.path.join('ut', 'cfg1.json'))
        cfg.init(report_mode=True)

        self._check(cfg, 'orientation', 'portrait')
        self._check(cfg, 'page_size', 'a4')
        self._check_hf(cfg, 'header', 'left', 'cfg1_hdr_left_val')
        self._check_hf(cfg, 'header', 'middle', 'cfg1_hdr_middle_val')
        self._check_hf(cfg, 'header', 'right', 'cfg1_hdr_right_val')
        self._check_hf(cfg, 'footer', 'left', 'cfg1_ftr_left_val')
        self._check_hf(cfg, 'footer', 'middle', 'cfg1_ftr_middle_val')
        self._check_hf(cfg, 'footer', 'right', 'cfg1_ftr_right_val')

    # -------------------
    def test_page_details_invalid(self):  # pylint: disable=too-many-statements
        services.logger.ut_clear()
        cfg = Cfg()
        cfg.cli_set('cfg_path', os.path.join('ut', 'cfg0.json'))
        cfg.init(report_mode=True)

        services.logger.ut_clear()
        cfg.page_info._tp_protocol['set_invalid'] = 'x'  # pylint: disable=protected-access
        # cause the abort
        x = cfg.page_info._tp_protocol['get_invalid']  # pylint: disable=protected-access, unused-variable
        self.assertEqual(2, len(services.logger.lines))
        self.assertEqual('err:abort called: bad item name: set_invalid', services.logger.lines[0])
        self.assertEqual('err:abort called: bad item name: get_invalid', services.logger.lines[1])

        services.logger.ut_clear()
        cfg.page_info._tp_report['set_invalid'] = 'x'  # pylint: disable=protected-access
        # cause the abort
        x = cfg.page_info._tp_report['get_invalid']  # pylint: disable=protected-access
        self.assertEqual(2, len(services.logger.lines))
        self.assertEqual('err:abort called: bad item name: set_invalid', services.logger.lines[0])
        self.assertEqual('err:abort called: bad item name: get_invalid', services.logger.lines[1])

        services.logger.ut_clear()
        cfg.page_info._trace['set_invalid'] = 'x'  # pylint: disable=protected-access
        x = cfg.page_info._trace['get_invalid']  # pylint: disable=protected-access
        self.assertEqual(2, len(services.logger.lines))
        self.assertEqual('err:abort called: bad item name: set_invalid', services.logger.lines[0])
        self.assertEqual('err:abort called: bad item name: get_invalid', services.logger.lines[1])

        services.logger.ut_clear()
        cfg.page_info._summary['set_invalid'] = 'x'  # pylint: disable=protected-access
        x = cfg.page_info._summary['get_invalid']  # pylint: disable=protected-access
        self.assertEqual(2, len(services.logger.lines))
        self.assertEqual('err:abort called: bad item name: set_invalid', services.logger.lines[0])
        self.assertEqual('err:abort called: bad item name: get_invalid', services.logger.lines[1])

        services.logger.ut_clear()
        cfg.page_info._summary['header']['set_invalid'] = 'x'  # pylint: disable=protected-access
        x = cfg.page_info._summary['header']['get_invalid']  # pylint: disable=protected-access
        self.assertEqual(2, len(services.logger.lines))
        self.assertEqual('err:abort called: bad item name: set_invalid', services.logger.lines[0])
        self.assertEqual('err:abort called: bad item name: get_invalid', services.logger.lines[1])

        services.logger.ut_clear()
        cfg.page_info._summary['footer']['set_invalid'] = 'x'  # pylint: disable=protected-access
        x = cfg.page_info._summary['footer']['get_invalid']  # pylint: disable=protected-access
        self.assertEqual(2, len(services.logger.lines))
        self.assertEqual('err:abort called: bad item name: set_invalid', services.logger.lines[0])
        self.assertEqual('err:abort called: bad item name: get_invalid', services.logger.lines[1])

        services.logger.ut_clear()
        x = cfg.page_info['orientation']  # noqa
        self.assertEqual(0, len(services.logger.lines))

        services.logger.ut_clear()
        x = cfg.page_info['page_size']  # noqa
        self.assertEqual(0, len(services.logger.lines))

        services.logger.ut_clear()
        x = cfg.page_info['invalid']  # noqa
        self.assertEqual(1, len(services.logger.lines))
        self.assertEqual('err:abort called: bad item name: invalid', services.logger.lines[0])

    # -------------------
    def _check(self, cfg, name, value):
        self.assertEqual(value, cfg.page_info._tp_protocol[name])  # pylint: disable=protected-access
        self.assertEqual(value, cfg.page_info._tp_report[name])  # pylint: disable=protected-access
        self.assertEqual(value, cfg.page_info._trace[name])  # pylint: disable=protected-access
        self.assertEqual(value, cfg.page_info._summary[name])  # pylint: disable=protected-access

    # -------------------
    def _check_hf(self, cfg, section, name, value):
        self.assertEqual(value, cfg.page_info._tp_protocol[section][name])  # pylint: disable=protected-access
        self.assertEqual(value, cfg.page_info._tp_report[section][name])  # pylint: disable=protected-access
        self.assertEqual(value, cfg.page_info._trace[section][name])  # pylint: disable=protected-access
        self.assertEqual(value, cfg.page_info._summary[section][name])  # pylint: disable=protected-access
