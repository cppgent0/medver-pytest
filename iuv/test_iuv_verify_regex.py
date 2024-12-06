import unittest

from src.medver_pytest import pth, services


# -------------------
class TestVerifyRegex(unittest.TestCase):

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
    def test_1_verify_regex_fail(self):
        pth.proto.protocol('tp-0360', 'test verify_regex fail')
        pth.proto.step('verify_regex - fail')

        pth.ver.verify_regex('abc', r'\d+', reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify('FAIL', result['result'], ['IUV-043', 'IUV-036'])
        pth.iuv.iuv_verify('matches r\'\\d+\'', result['expected_formatted'], 'IUV-060')
        pth.iuv.iuv_verify('str', result['expected_type'], 'IUV-023')
        pth.iuv.iuv_verify('abc', result['actual_formatted'], 'IUV-023')
        pth.iuv.iuv_verify('str', result['actual_type'], 'IUV-023')
        pth.iuv.iuv_verify('test_iuv_verify_regex', result['location'][0:21], 'IUV-062')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (str)     : matches r\'\\d+\'', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (str)     : abc', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_1_verify_regex_pass(self):
        pth.proto.protocol('tp-0361', 'test verify_regex pass')
        pth.proto.step('verify_regex - pass')

        pth.ver.verify_regex('123', r'\d+', reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify('PASS', result['result'], ['IUV-043', 'IUV-021'])
        pth.iuv.iuv_verify('matches r\'\\d+\'', result['expected_formatted'], 'IUV-060')
        pth.iuv.iuv_verify('str', result['expected_type'], 'IUV-023')
        pth.iuv.iuv_verify('123', result['actual_formatted'], 'IUV-023')
        pth.iuv.iuv_verify('str', result['actual_type'], 'IUV-023')
        pth.iuv.iuv_verify('test_iuv_verify_regex', result['location'][0:21], 'IUV-062')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
