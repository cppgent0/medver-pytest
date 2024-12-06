import os
import sys
import unittest

from src.medver_pytest import services
from src.medver_pytest.cfg import Cfg
from tools.xplat_utils.utils_logger import UtilsLogger as logger
from ut.mocks.mock_logger import MockLogger


# -------------------
class TestUtCfg(unittest.TestCase):

    # --------------------
    @classmethod
    def setUpClass(cls):
        pass

    # -------------------
    def setUp(self):
        logger.line('')
        self.previous = None
        services.logger = MockLogger()

    # -------------------
    def tearDown(self):
        pass

    # --------------------
    @classmethod
    def tearDownClass(cls):
        pass

    # -------------------
    def test_cfg_nofile(self):
        services.logger.ut_clear()
        cfg = Cfg()
        path = os.path.join('ut', 'missing.json')
        cfg.cli_set('cfg_path', path)
        cfg.init(report_mode=True)

        self.assertEqual(1, len(services.logger.lines))
        self.assertEqual(f'warn:cfg_path "{path}" not found', services.logger.lines[0])

    # -------------------
    def test_cfg_default(self):
        services.logger.ut_clear()
        cfg = Cfg()
        cfg.init(report_mode=True)
        self.assertEqual('cfg.json', cfg.cfg_path)
        self.assertEqual(0, len(services.logger.lines))

    # -------------------
    def test_cfg_cli_parse(self):
        services.logger.ut_clear()
        services.cfg = Cfg()
        sys.argv = [
            'ut',
            '--iuvmode',
            '--cfg_path=ut2.json',
            '--test_run_type=dryrun',
            '--test_run_id=24',
        ]
        services.cfg.cli_parse()
        services.cfg._cli.save()  # pylint: disable=protected-access
        services.cfg._cli.override()  # pylint: disable=protected-access
        self.assertEqual(services.cfg.iuvmode, True)
        self.assertEqual(services.cfg.cfg_path, 'ut2.json')
        self.assertEqual(services.cfg.test_run_type, 'dryrun')
        self.assertEqual(services.cfg.test_run_id, '24')

    # -------------------
    def test_cfg_valid_cfg0(self):
        services.logger.ut_clear()
        cfg = Cfg()
        cfg.cli_set('cfg_path', os.path.join('ut', 'cfg0.json'))
        cfg.init(report_mode=True)

        cfg.page_info.set_tp_protocol_cfg()
        self.assertEqual('landscape', cfg.page_info.orientation)
        self.assertEqual('letter', cfg.page_info.page_size)
        self.assertEqual('cfg0_hdr_left_val', cfg.page_info.header.left)
        self.assertEqual('cfg0_hdr_middle_val', cfg.page_info.header.middle)
        self.assertEqual('cfg0_hdr_right_val', cfg.page_info.header.right)
        self.assertEqual('cfg0_ftr_left_val', cfg.page_info.footer.left)
        self.assertEqual('cfg0_ftr_middle_val', cfg.page_info.footer.middle)
        self.assertEqual('cfg0_ftr_right_val', cfg.page_info.footer.right)

        cfg.page_info.set_tp_report_cfg()
        self.assertEqual('landscape', cfg.page_info.orientation)
        self.assertEqual('letter', cfg.page_info.page_size)
        self.assertEqual('cfg0_hdr_left_val', cfg.page_info.header.left)
        self.assertEqual('cfg0_hdr_middle_val', cfg.page_info.header.middle)
        self.assertEqual('cfg0_hdr_right_val', cfg.page_info.header.right)
        self.assertEqual('cfg0_ftr_left_val', cfg.page_info.footer.left)
        self.assertEqual('cfg0_ftr_middle_val', cfg.page_info.footer.middle)
        self.assertEqual('cfg0_ftr_right_val', cfg.page_info.footer.right)

        cfg.page_info.set_trace_cfg()
        self.assertEqual('landscape', cfg.page_info.orientation)
        self.assertEqual('letter', cfg.page_info.page_size)
        self.assertEqual('cfg0_hdr_left_val', cfg.page_info.header.left)
        self.assertEqual('cfg0_hdr_middle_val', cfg.page_info.header.middle)
        self.assertEqual('cfg0_hdr_right_val', cfg.page_info.header.right)
        self.assertEqual('cfg0_ftr_left_val', cfg.page_info.footer.left)
        self.assertEqual('cfg0_ftr_middle_val', cfg.page_info.footer.middle)
        self.assertEqual('cfg0_ftr_right_val', cfg.page_info.footer.right)

        cfg.page_info.set_summary_cfg()
        self.assertEqual('landscape', cfg.page_info.orientation)
        self.assertEqual('letter', cfg.page_info.page_size)
        self.assertEqual('cfg0_hdr_left_val', cfg.page_info.header.left)
        self.assertEqual('cfg0_hdr_middle_val', cfg.page_info.header.middle)
        self.assertEqual('cfg0_hdr_right_val', cfg.page_info.header.right)
        self.assertEqual('cfg0_ftr_left_val', cfg.page_info.footer.left)
        self.assertEqual('cfg0_ftr_middle_val', cfg.page_info.footer.middle)
        self.assertEqual('cfg0_ftr_right_val', cfg.page_info.footer.right)

    # -------------------
    def test_cfg_valid_cfg1(self):
        services.logger.ut_clear()
        cfg = Cfg()
        cfg.cli_set('cfg_path', os.path.join('ut', 'cfg1.json'))
        cfg.init(report_mode=True)

        cfg.page_info.set_tp_protocol_cfg()
        self.assertEqual('portrait', cfg.page_info.orientation)
        self.assertEqual('a4', cfg.page_info.page_size)
        self.assertEqual('cfg1_hdr_left_val', cfg.page_info.header.left)
        self.assertEqual('cfg1_hdr_middle_val', cfg.page_info.header.middle)
        self.assertEqual('cfg1_hdr_right_val', cfg.page_info.header.right)
        self.assertEqual('cfg1_ftr_left_val', cfg.page_info.footer.left)
        self.assertEqual('cfg1_ftr_middle_val', cfg.page_info.footer.middle)
        self.assertEqual('cfg1_ftr_right_val', cfg.page_info.footer.right)

        cfg.page_info.set_tp_report_cfg()
        self.assertEqual('portrait', cfg.page_info.orientation)
        self.assertEqual('a4', cfg.page_info.page_size)
        self.assertEqual('cfg1_hdr_left_val', cfg.page_info.header.left)
        self.assertEqual('cfg1_hdr_middle_val', cfg.page_info.header.middle)
        self.assertEqual('cfg1_hdr_right_val', cfg.page_info.header.right)
        self.assertEqual('cfg1_ftr_left_val', cfg.page_info.footer.left)
        self.assertEqual('cfg1_ftr_middle_val', cfg.page_info.footer.middle)
        self.assertEqual('cfg1_ftr_right_val', cfg.page_info.footer.right)

        cfg.page_info.set_trace_cfg()
        self.assertEqual('portrait', cfg.page_info.orientation)
        self.assertEqual('a4', cfg.page_info.page_size)
        self.assertEqual('cfg1_hdr_left_val', cfg.page_info.header.left)
        self.assertEqual('cfg1_hdr_middle_val', cfg.page_info.header.middle)
        self.assertEqual('cfg1_hdr_right_val', cfg.page_info.header.right)
        self.assertEqual('cfg1_ftr_left_val', cfg.page_info.footer.left)
        self.assertEqual('cfg1_ftr_middle_val', cfg.page_info.footer.middle)
        self.assertEqual('cfg1_ftr_right_val', cfg.page_info.footer.right)

        cfg.page_info.set_summary_cfg()
        self.assertEqual('portrait', cfg.page_info.orientation)
        self.assertEqual('a4', cfg.page_info.page_size)
        self.assertEqual('cfg1_hdr_left_val', cfg.page_info.header.left)
        self.assertEqual('cfg1_hdr_middle_val', cfg.page_info.header.middle)
        self.assertEqual('cfg1_hdr_right_val', cfg.page_info.header.right)
        self.assertEqual('cfg1_ftr_left_val', cfg.page_info.footer.left)
        self.assertEqual('cfg1_ftr_middle_val', cfg.page_info.footer.middle)
        self.assertEqual('cfg1_ftr_right_val', cfg.page_info.footer.right)

    # -------------------
    def test_cfg_invalid_1(self):
        services.logger.ut_clear()
        cfg = Cfg()
        cfg.iuvmode = False
        cfg.cli_set('cfg_path', None)

        cfg.outdir = 'missing'
        cfg.storage_type = 'bad_storage'
        cfg.test_run_type = 'bad_type'
        cfg.test_run_id = None
        cfg.dts_format = None
        cfg.use_utc = None
        cfg.report_types = None

        cfg._check()  # pylint: disable=protected-access
        self.assertEqual(10, len(services.logger.lines))
        self.assertEqual('err:cfg_path is None; must be a valid path to a cfg json file', services.logger.lines[0])
        self.assertEqual('err:outdir is not a valid dir; does it exist?: missing', services.logger.lines[1])
        self.assertEqual('err:storage_type can only be [\'local\', \'shared\'], found: bad_storage',
                         services.logger.lines[2])
        self.assertEqual('err:test_run_type can only be [\'formal\', \'dryrun\', \'dev\'], found: bad_type',
                         services.logger.lines[3])
        self.assertEqual('err:test_run_id is None; must be a valid test run id', services.logger.lines[4])
        self.assertEqual('err:dts_format is None; must be a valid DTS format', services.logger.lines[5])
        self.assertEqual('err:use_utc is None; must be True or False', services.logger.lines[6])
        self.assertEqual('err:report_types is None; must be a list', services.logger.lines[7])

        self.assertEqual('err:abort called: cfg error found', services.logger.lines[8])
        self.assertEqual('err:ut: cfg error found', services.logger.lines[9])

    # -------------------
    def test_cfg_invalid_2(self):
        services.logger.ut_clear()
        cfg = Cfg()
        cfg.iuvmode = False
        cfg.cfg_path = os.path.join('ut', 'cfg0.json')

        cfg.storage_type = 'shared'
        cfg.storage_shared_dir = 'missing2'
        cfg.report_types = []

        cfg._check()  # pylint: disable=protected-access
        self.assertEqual(3, len(services.logger.lines))
        self.assertEqual('err:storage_shared_dir is not a valid dir; does it exist?: missing2',
                         services.logger.lines[0])

        self.assertEqual('err:abort called: cfg error found', services.logger.lines[1])
        self.assertEqual('err:ut: cfg error found', services.logger.lines[2])

    # -------------------
    def test_cfg_invalid_3(self):
        services.logger.ut_clear()
        cfg = Cfg()
        cfg.iuvmode = False
        cfg.cfg_path = os.path.join('ut', 'cfg0.json')

        cfg.storage_type = 'shared'
        cfg.storage_shared_dir = 'out'
        cfg.report_types = ['bad']

        cfg._check()  # pylint: disable=protected-access
        self.assertEqual(3, len(services.logger.lines))
        self.assertEqual('err:report_types can only be [\'txt\', \'pdf\', \'docx\', \'min-html\'], found: bad',
                         services.logger.lines[0])

        self.assertEqual('err:abort called: cfg error found', services.logger.lines[1])
        self.assertEqual('err:ut: cfg error found', services.logger.lines[2])
