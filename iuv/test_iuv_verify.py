import unittest

from src.medver_pytest import pth, services


# -------------------
class TestVerify(unittest.TestCase):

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
    def test_1_verify_fail(self):
        pth.proto.protocol('tp-0201', 'test verify()')
        pth.proto.step('verify - fail')

        pth.ver.verify(False, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify('FAIL', result['result'], ['IUV-039', 'IUV-036'])
        pth.iuv.iuv_verify('True', result['expected_formatted'], 'IUV-038')
        pth.iuv.iuv_verify('bool', result['expected_type'], 'IUV-038')
        pth.iuv.iuv_verify('False', result['actual_formatted'], 'IUV-038')
        pth.iuv.iuv_verify('bool', result['actual_type'], 'IUV-038')
        pth.iuv.iuv_verify('test_iuv_verify', result['location'][0:15], 'IUV-062')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (bool)    : True', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (bool)    : False', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_1_verify_pass(self):
        pth.proto.protocol('tp-0204', 'test verify()')
        pth.proto.step('verify - pass')

        pth.ver.verify(True, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify('PASS', result['result'], ['IUV-039', 'IUV-021'])
        pth.iuv.iuv_verify('True', result['expected_formatted'], 'IUV-038')
        pth.iuv.iuv_verify('bool', result['expected_type'], 'IUV-038')
        pth.iuv.iuv_verify('True', result['actual_formatted'], 'IUV-038')
        pth.iuv.iuv_verify('bool', result['actual_type'], 'IUV-038')
        pth.iuv.iuv_verify('test_iuv_verify', result['location'][0:15], 'IUV-062')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
