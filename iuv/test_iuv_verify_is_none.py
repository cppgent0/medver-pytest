import unittest

from src.medver_pytest import pth, services


# -------------------
class TestVerifyIsNone(unittest.TestCase):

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
    def test_1_verify_is_none_fail(self):
        pth.proto.protocol('tp-0280', 'test verify_is_none()')
        pth.proto.step('verify_is_none - fail')

        pth.ver.verify_is_none(1, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify('FAIL', result['result'], ['IUV-063', 'IUV-036'])
        pth.iuv.iuv_verify('None', result['expected_formatted'], 'IUV-053')
        pth.iuv.iuv_verify('NoneType', result['expected_type'], 'IUV-053')
        pth.iuv.iuv_verify('1', result['actual_formatted'], 'IUV-020')
        pth.iuv.iuv_verify('int', result['actual_type'], 'IUV-020')
        pth.iuv.iuv_verify('test_iuv_verify_is_none', result['location'][0:23], 'IUV-062')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (NoneType): None', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (int)     : 1', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_1_verify_is_none_pass(self):
        pth.proto.protocol('tp-0281', 'test verify_is_none()')
        pth.proto.step('verify_is_none - pass')

        pth.ver.verify_is_none(None, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify('PASS', result['result'], ['IUV-051', 'IUV-021'])
        pth.iuv.iuv_verify('None', result['expected_formatted'], 'IUV-053')
        pth.iuv.iuv_verify('NoneType', result['expected_type'], 'IUV-053')
        pth.iuv.iuv_verify('None', result['actual_formatted'], 'IUV-053')
        pth.iuv.iuv_verify('NoneType', result['actual_type'], 'IUV-053')
        pth.iuv.iuv_verify('test_iuv_verify_is_none', result['location'][0:23], 'IUV-062')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
