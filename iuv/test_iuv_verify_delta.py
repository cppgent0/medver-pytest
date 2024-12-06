import unittest

from src.medver_pytest import pth, services


# -------------------
class TestVerifyDelta(unittest.TestCase):
    # --------------------
    @classmethod
    def setUpClass(cls):
        pass

    # -------------------
    def setUp(self):
        services.cfg.cli_set('iuvmode', True)
        pth.init()
        pth.iuv.init_each_test()

        self.aborted = False
        self.exp_lines = []

    # -------------------
    def tearDown(self):
        pth.iuv.iuv_verify(len(self.exp_lines), len(pth.iuv.logger_lines), 'IUV-015')
        for i in range(len(pth.iuv.logger_lines)):  # pylint: disable=consider-using-enumerate
            pth.iuv.iuv_verify(self.exp_lines[i], pth.iuv.logger_lines[i], 'IUV-015')
        pth.iuv.iuv_verify(self.aborted, pth.iuv.abort_called, 'IUV-014')

    # --------------------
    @classmethod
    def tearDownClass(cls):
        pth.term()

    # --------------------
    def test_1_verify_delta_fail(self):
        pth.proto.protocol('tp-0210', 'test verify_delta fail')
        pth.proto.step('verify_delta - fail')

        # within 1.0 +/-0.1
        pth.ver.verify_delta(1.0, 1.2, 0.1, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        pth.iuv.iuv_verify('FAIL', result['result'], ['IUV-054', 'IUV-036'])
        pth.iuv.iuv_verify('1.0 +/-0.1', result['expected_formatted'], 'IUV-024')
        pth.iuv.iuv_verify('float', result['expected_type'], 'IUV-024')
        pth.iuv.iuv_verify(str(1.2), result['actual_formatted'], 'IUV-024')
        pth.iuv.iuv_verify('float', result['actual_type'], 'IUV-024')
        pth.iuv.iuv_verify('test_iuv_verify_delta', result['location'][0:21], 'IUV-062')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (float)   : 1.0 +/-0.1', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (float)   : 1.2', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_1_verify_delta_pass(self):
        pth.proto.protocol('tp-0211', 'test verify_delta pass')
        pth.proto.step('verify_delta - pass')

        # within 1.0 +/-0.2
        pth.ver.verify_delta(1.0, 1.2, 0.2, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        pth.iuv.iuv_verify('PASS', result['result'], ['IUV-054', 'IUV-021'])
        pth.iuv.iuv_verify('1.0 +/-0.2', result['expected_formatted'], 'IUV-024')
        pth.iuv.iuv_verify('float', result['expected_type'], 'IUV-024')
        pth.iuv.iuv_verify(str(1.2), result['actual_formatted'], 'IUV-024')
        pth.iuv.iuv_verify('float', result['actual_type'], 'IUV-024')
        pth.iuv.iuv_verify('test_iuv_verify_delta', result['location'][0:21], 'IUV-062')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')

    # --------------------
    def test_2_verify_delta_pct_fail(self):
        pth.proto.protocol('tp-0212', 'test verify_delta_pct fail')
        pth.proto.step('verify_delta_pct - fail')

        # within 1.0 +/-1%
        pth.ver.verify_delta_pct(1.0, 1.2, 10, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        pth.iuv.iuv_verify('FAIL', result['result'], ['IUV-055', 'IUV-036'])
        pth.iuv.iuv_verify('1.0 +/-10%', result['expected_formatted'], 'IUV-024')
        pth.iuv.iuv_verify('float', result['expected_type'], 'IUV-024')
        pth.iuv.iuv_verify(str(1.2), result['actual_formatted'], 'IUV-024')
        pth.iuv.iuv_verify('float', result['actual_type'], 'IUV-024')
        pth.iuv.iuv_verify('test_iuv_verify_delta', result['location'][0:21], 'IUV-062')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (float)   : 1.0 +/-10%', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (float)   : 1.2', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_2_verify_delta_pct_pass(self):
        pth.proto.protocol('tp-0213', 'test verify_delta_pct pass')
        pth.proto.step('verify_delta_pct - pass')

        # within 1.0 +/-2%
        pth.ver.verify_delta_pct(1.0, 1.2, 20, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        pth.iuv.iuv_verify('PASS', result['result'], ['IUV-055', 'IUV-021'])
        pth.iuv.iuv_verify('1.0 +/-20%', result['expected_formatted'], 'IUV-024')
        pth.iuv.iuv_verify('float', result['expected_type'], 'IUV-024')
        pth.iuv.iuv_verify(str(1.2), result['actual_formatted'], 'IUV-024')
        pth.iuv.iuv_verify('float', result['actual_type'], 'IUV-024')
        pth.iuv.iuv_verify('test_iuv_verify_delta', result['location'][0:21], 'IUV-062')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')

    # --------------------
    def test_3_verify_delta_invalid(self):
        pth.proto.protocol('tp-0214', 'test verify_delta_pct invalid')
        pth.proto.step('verify_delta_pct - invalid tolerance')

        # tolerance must be >= 0
        self.aborted = True
        self.exp_lines = [
            'ERR  abort called: invalid rel_tolerance, must be >= 0; at test_iuv_verify_delta.py(132)',
        ]
        pth.ver.verify_delta_pct(1.0, 1.2, -1, reqids='MOCK-001')
