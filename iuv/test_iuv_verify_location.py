import unittest

from iuv.nested1.helper_nested1 import Nested1Helper
from iuv.nested1.nested2.helper_nested2 import Nested2Helper
from src.medver_pytest import pth, services


# -------------------
class TestVerifyLocation(unittest.TestCase):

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
    def test_1_location_fail(self):
        pth.proto.protocol('tp-0390', 'test verify() location')
        pth.proto.step('verify location - fail')

        pth.ver.verify_true(False, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify('FAIL', result['result'], ['IUV-039', 'IUV-036'])
        pth.iuv.iuv_verify('test_iuv_verify_location', result['location'][0:24], 'IUV-062')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (bool)    : True', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (bool)    : False', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_2_location_pass(self):
        pth.proto.protocol('tp-0391', 'test verify() location')
        pth.proto.step('verify location - pass')

        pth.ver.verify_true(True, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify('PASS', result['result'], ['IUV-039', 'IUV-021'])
        pth.iuv.iuv_verify('test_iuv_verify_location', result['location'][0:24], 'IUV-062')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')

    # --------------------
    def test_3_location_1nested_pass(self):
        pth.proto.protocol('tp-0392', 'test verify() location when nested 1 level')
        pth.proto.step('verify - fail')

        helper = Nested1Helper()
        helper.test_pass(pth)

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify('PASS', result['result'], ['IUV-039', 'IUV-021'])
        pth.iuv.iuv_verify('helper_nested1', result['location'][0:14], 'IUV-062')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')

    # --------------------
    def test_4_location_1nested_fail(self):
        pth.proto.protocol('tp-0393', 'test verify() location when nested 1 level')
        pth.proto.step('verify - fail')

        helper = Nested1Helper()
        helper.test_fail(pth)

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify('FAIL', result['result'], ['IUV-039', 'IUV-021'])
        pth.iuv.iuv_verify('helper_nested1', result['location'][0:14], 'IUV-062')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (bool)    : True', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (bool)    : False', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_5_location_2nested_pass(self):
        pth.proto.protocol('tp-0394', 'test verify() location when nested 2 levels')
        pth.proto.step('verify - fail')

        helper = Nested2Helper()
        helper.test_pass(pth)

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify('PASS', result['result'], ['IUV-039', 'IUV-021'])
        pth.iuv.iuv_verify('helper_nested2', result['location'][0:14], 'IUV-062')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')

    # --------------------
    def test_6_location_2nested_fail(self):
        pth.proto.protocol('tp-0395', 'test verify() location when nested 2 levels')
        pth.proto.step('verify - fail')

        helper = Nested2Helper()
        helper.test_fail(pth)

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify('FAIL', result['result'], ['IUV-039', 'IUV-021'])
        pth.iuv.iuv_verify('helper_nested2', result['location'][0:14], 'IUV-062')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (bool)    : True', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (bool)    : False', pth.iuv.stdout_lines[1], 'IUV-061')
