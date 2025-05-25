import os
import sys
import unittest

from falcon_logger import FalconLogger

from src.medver_pytest import pth, services
from src.medver_pytest.constants import Constants

logger = FalconLogger()


# -------------------
class TestReport(unittest.TestCase):
    exp_files = []

    # --------------------
    @classmethod
    def setUpClass(cls):
        services.cfg.cli_set('iuvmode', True)
        pth.init_iuv()

    # -------------------
    def setUp(self):
        pth.iuv.init_each_test()

    # -------------------
    def tearDown(self):
        self._check_files_exist(self.exp_files)

    # --------------------
    @classmethod
    def tearDownClass(cls):
        pass

    # --------------------
    def _set_cli(self, num):
        if num != 0:
            # copy some files so the current iuv dir has some common data in it
            os.system(f'cp out/iuv0/iuv_verify*.json out/iuv{num}/')

        path = os.path.join('iuv', f'cfg{num}.json')
        sys.argv = ['iuv', '--iuvmode', f'--cfg_path={path}']
        pth.cfg.cli_parse()

    # --------------------
    def _check_files_exist(self, exp):
        logger.line('checking report files:')
        ok = True
        extensions = ['docx', 'pdf', 'txt']
        valid_files = [
            Constants.summary_fname,
            Constants.tp_protocol_fname,
            Constants.tp_report_fname,
            Constants.trace_fname
        ]

        for fname in valid_files:
            for ext in extensions:
                path = os.path.join(pth.cfg.outdir, f'{fname}.{ext}')
                foundit = os.path.isfile(path)
                if ext in exp and foundit:
                    is_there = 'exists'
                    passing = 'pass'
                elif ext not in exp and not foundit:
                    is_there = 'missing'
                    passing = 'pass'
                elif ext in exp and not foundit:
                    is_there = 'missing'
                    passing = 'fail'
                    ok = False
                else:  # ext not in exp and foundit
                    is_there = 'exists'
                    passing = 'fail'
                    ok = False

                logger.line(f'   checking: {is_there: <7} {passing: <4} {path}')  # ext:{ext} exp:{exp}')

        self.assertTrue(ok)

    # --------------------
    def test_0_report(self):
        # === cfg0.json
        self.exp_files = ['docx', 'pdf', 'txt']

        self._set_cli(0)
        pth.init(report_mode=True)
        pth.report()
        pth.term()

        pth.iuv.iuv_verify(False, pth.iuv.abort_called, 'IUV-014')
        # Note: can't test for a specific number of log lines
        # since it depends on how many test scripts are run
        # for line in pth.iuv.logger_lines:
        #     logger.dbg(line)
        pth.iuv.iuv_verify(True, len(pth.iuv.logger_lines) >= 5, 'IUV-015')

    # --------------------
    def test_1_report(self):
        # === cfg1.json - tests portrait and a4
        self.exp_files = ['docx', 'pdf', 'txt']

        self._set_cli(1)
        pth.init(report_mode=True)
        pth.report()
        pth.term()

        pth.iuv.iuv_verify(False, pth.iuv.abort_called, 'IUV-014')
        pth.iuv.iuv_verify(True, len(pth.iuv.logger_lines) >= 8, 'IUV-015')

    # --------------------
    def test_2_report(self):
        # === cfg2.json - tests page# in all header and footer areas
        self.exp_files = ['docx', 'pdf', 'txt']

        self._set_cli(2)
        pth.init(report_mode=False)
        pth.report()
        pth.term()

        pth.iuv.iuv_verify(False, pth.iuv.abort_called, 'IUV-014')
        pth.iuv.iuv_verify(True, len(pth.iuv.logger_lines) >= 8, 'IUV-015')

    # --------------------
    def test_3_report(self):
        # === cfg3.json - gen only txt
        self.exp_files = ['txt']

        path = self._set_cli(3)
        pth.init(report_mode=False)
        pth.cfg.cfg_path = path
        pth.report()
        pth.term()

        pth.iuv.iuv_verify(False, pth.iuv.abort_called, 'IUV-014')
        pth.iuv.iuv_verify(True, len(pth.iuv.logger_lines) >= 4, 'IUV-015')

    # --------------------
    def test_4_report(self):
        # === cfg4.json - gen only pdf
        self.exp_files = ['pdf']

        self._set_cli(4)
        pth.init(report_mode=False)
        pth.report()
        pth.term()

        pth.iuv.iuv_verify(False, pth.iuv.abort_called, 'IUV-014')
        pth.iuv.iuv_verify(True, len(pth.iuv.logger_lines) >= 4, 'IUV-015')

    # --------------------
    def test_5_report(self):
        # === cfg5.json - gen only docx
        self.exp_files = ['docx']

        self._set_cli(5)
        pth.init(report_mode=False)
        pth.report()
        pth.term()

        pth.iuv.iuv_verify(False, pth.iuv.abort_called, 'IUV-014')
        pth.iuv.iuv_verify(True, len(pth.iuv.logger_lines) >= 4, 'IUV-015')

    # --------------------
    def test_6_report(self):
        # === cfg6.json - tp_report orientation does not match tp_protocol
        # throws an abort() tp_protocol orientation does not match tp_report orientation
        self.exp_files = []

        self._set_cli(6)
        pth.init(report_mode=False)
        pth.report()
        pth.term()

        pth.iuv.iuv_verify(False, pth.iuv.abort_called, 'IUV-014')
        pth.iuv.iuv_verify(True, len(pth.iuv.logger_lines) >= 2, 'IUV-015')

    # --------------------
    def test_7_report(self):
        # === cfg7.json - bad page_size for pdf
        # throws an abort() unknown page size
        self.exp_files = []

        self._set_cli(7)
        pth.init(report_mode=False)
        pth.report()
        pth.term()

    # --------------------
    def test_8_report(self):
        # === cfg8.json - bad page_size for docx
        # throws an abort() unknown page size
        self.exp_files = []

        self._set_cli(8)
        pth.init(report_mode=True)
        pth.report()
        pth.term()
