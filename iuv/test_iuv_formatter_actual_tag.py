import unittest

from src.medver_pytest import pth, services


# -------------------
class TestFormatterActualTag(unittest.TestCase):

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
    def test_4_actual_tag_fail(self):
        pth.proto.protocol('tp-0100', 'test the formatter with expected tag')
        pth.proto.step('actual_tag is "same" - fail')

        fmt = pth.ver.get_formatter()
        fmt.format = '0x%02X'
        fmt.actual_tag = 'same'

        # equal so report should show "0x22" and "same"
        pth.ver.verify_equal(0x23, 0xFF, reqids='MOCK-001', formatter=fmt)

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has hex format; actual is "same"
        pth.iuv.iuv_verify('FAIL', result['result'], 'IUV-036')
        pth.iuv.iuv_verify('0x23', result['expected_formatted'], 'IUV-035')
        pth.iuv.iuv_verify('int', result['expected_type'], 'IUV-035')
        pth.iuv.iuv_verify('same', result['actual_formatted'], 'IUV-035')
        pth.iuv.iuv_verify('int', result['actual_type'], 'IUV-035')

        # check formatter info
        formatter = result['formatter']
        pth.iuv.iuv_verify('same', formatter['actual_tag'], 'IUV-030')
        pth.iuv.iuv_verify(False, formatter['as_hex'], 'IUV-030')
        pth.iuv.iuv_verify('0x%02X', formatter['format'], 'IUV-030')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (int)     : 0x23', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (int)     : same', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_4_actual_tag_pass(self):
        pth.proto.protocol('tp-0101', 'test the formatter with expected tag')
        pth.proto.step('actual_tag is "same" - pass')

        fmt = pth.ver.get_formatter()
        fmt.format = '0x%02X'
        fmt.actual_tag = 'same'

        # equal so report should show "0x22" and "same"
        pth.ver.verify_equal(0x23, 0x23, reqids='MOCK-001', formatter=fmt)

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has hex format; actual is "same"
        pth.iuv.iuv_verify('PASS', result['result'], 'IUV-021')
        pth.iuv.iuv_verify('0x23', result['expected_formatted'], 'IUV-035')
        pth.iuv.iuv_verify('int', result['expected_type'], 'IUV-035')
        pth.iuv.iuv_verify('same', result['actual_formatted'], 'IUV-035')
        pth.iuv.iuv_verify('int', result['actual_type'], 'IUV-035')

        # check formatter info
        formatter = result['formatter']
        pth.iuv.iuv_verify('same', formatter['actual_tag'], 'IUV-030')
        pth.iuv.iuv_verify(False, formatter['as_hex'], 'IUV-030')
        pth.iuv.iuv_verify('0x%02X', formatter['format'], 'IUV-030')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
