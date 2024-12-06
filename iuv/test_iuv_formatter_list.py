import unittest

from src.medver_pytest import pth, services


# -------------------
class TestFormatterList(unittest.TestCase):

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
    def test_1_no_formatting_list_fail(self):
        pth.proto.protocol('tp-0160', 'test the formatter with no formatting')
        pth.proto.step('normal - list - fail')

        pth.ver.verify_equal([1, 2], [1, 3], reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has list format
        pth.iuv.iuv_verify('FAIL', result['result'], 'IUV-036')
        pth.iuv.iuv_verify(str([1, 2]), result['expected_formatted'], 'IUV-025')
        pth.iuv.iuv_verify('list', result['expected_type'], 'IUV-025')
        pth.iuv.iuv_verify(str([1, 3]), result['actual_formatted'], 'IUV-025')
        pth.iuv.iuv_verify('list', result['actual_type'], 'IUV-025')

        # check formatter is None
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter, 'IUV-022')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (list)    : [1, 2]', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (list)    : [1, 3]', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_1_no_formatting_list_pass(self):
        pth.proto.protocol('tp-0161', 'test the formatter with no formatting')
        pth.proto.step('normal - list - pass')

        pth.ver.verify_equal([1, 2], [1, 2], reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has list format
        pth.iuv.iuv_verify('PASS', result['result'], 'IUV-021')
        pth.iuv.iuv_verify(str([1, 2]), result['expected_formatted'], 'IUV-025')
        pth.iuv.iuv_verify('list', result['expected_type'], 'IUV-025')
        pth.iuv.iuv_verify(str([1, 2]), result['actual_formatted'], 'IUV-025')
        pth.iuv.iuv_verify('list', result['actual_type'], 'IUV-025')

        # check formatter is None
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter, 'IUV-022')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
