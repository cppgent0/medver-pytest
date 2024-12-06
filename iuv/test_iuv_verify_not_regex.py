import unittest

from src.medver_pytest import pth, services


# -------------------
class TestVerifyNotRegex(unittest.TestCase):

    # --------------------
    @classmethod
    def setUpClass(cls):
        pass

    # -------------------
    def setUp(self):
        services.cfg.cli_set('iuvmode', True)
        pth.init()
        pth.iuv.init_each_test()

    # -------------------
    def tearDown(self):
        pass

    # --------------------
    @classmethod
    def tearDownClass(cls):
        pth.term()

        pth.iuv.iuv_verify(0, len(pth.iuv.logger_lines), 'IUV-015')
        pth.iuv.iuv_verify(False, pth.iuv.abort_called, 'IUV-014')

    # --------------------
    def test_1_verify_not_regex_fail(self):
        pth.proto.protocol('tp-0350', 'test verify_not_regex fail')
        pth.proto.step('verify_not_regex - fail')

        pth.ver.verify_not_regex('123', r'\d+', reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify('FAIL', result['result'], ['IUV-042', 'IUV-036'])
        pth.iuv.iuv_verify('does not match r\'\\d+\'', result['expected_formatted'], 'IUV-044')
        pth.iuv.iuv_verify('str', result['expected_type'], 'IUV-044')
        pth.iuv.iuv_verify('123', result['actual_formatted'], 'IUV-044')
        pth.iuv.iuv_verify('str', result['actual_type'], 'IUV-044')
        pth.iuv.iuv_verify('test_iuv_verify_not_regex', result['location'][0:25], 'IUV-062')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (str)     : does not match r\'\\d+\'', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (str)     : 123', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_1_verify_not_regex_pass(self):
        pth.proto.protocol('tp-0351', 'test verify_not_regex pass')
        pth.proto.step('verify_not_regex - pass')

        pth.ver.verify_not_regex('abc', r'\d+', reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify('PASS', result['result'], ['IUV-042', 'IUV-021'])
        pth.iuv.iuv_verify('does not match r\'\\d+\'', result['expected_formatted'], 'IUV-044')
        pth.iuv.iuv_verify('str', result['expected_type'], 'IUV-044')
        pth.iuv.iuv_verify('abc', result['actual_formatted'], 'IUV-044')
        pth.iuv.iuv_verify('str', result['actual_type'], 'IUV-044')
        pth.iuv.iuv_verify('test_iuv_verify_not_regex', result['location'][0:25], 'IUV-062')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
