import unittest

from src.medver_pytest import pth, services


# -------------------
class TestFormatterStr(unittest.TestCase):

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
    def test_1_no_formatting_str_fail(self):
        pth.proto.protocol('tp-0170', 'test formatter - str')
        pth.proto.step('normal - str - fail')

        pth.ver.verify_equal('abc', '', reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has str format
        pth.iuv.iuv_verify('FAIL', result['result'], 'IUV-036')
        pth.iuv.iuv_verify('abc', result['expected_formatted'], 'IUV-023')
        pth.iuv.iuv_verify('str', result['expected_type'], 'IUV-023')
        pth.iuv.iuv_verify('', result['actual_formatted'], 'IUV-023')
        pth.iuv.iuv_verify('str', result['actual_type'], 'IUV-023')

        # check formatter is None
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter, 'IUV-022')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (str)     : abc', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (str)     : ', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_1_no_formatting_str_pass(self):
        pth.proto.protocol('tp-0171', 'test formatter - str')
        pth.proto.step('normal - str - pass')

        pth.ver.verify_equal('abc', 'abc', reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has str format
        pth.iuv.iuv_verify('PASS', result['result'], 'IUV-021')
        pth.iuv.iuv_verify('abc', result['expected_formatted'], 'IUV-023')
        pth.iuv.iuv_verify('str', result['expected_type'], 'IUV-023')
        pth.iuv.iuv_verify('abc', result['actual_formatted'], 'IUV-023')
        pth.iuv.iuv_verify('str', result['actual_type'], 'IUV-023')

        # check formatter is None
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter, 'IUV-022')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')

    # --------------------
    def test_2_as_hex_str_fail(self):
        pth.proto.protocol('tp-0172', 'test formatter - str with default hex')
        pth.proto.step('as_hex - str - fail')

        fmt = pth.ver.get_formatter()
        fmt.as_hex = True  # uses 08X format

        pth.ver.verify_equal('abc', 'def', reqids='MOCK-001', formatter=fmt)

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has default hex format
        pth.iuv.iuv_verify('FAIL', result['result'], 'IUV-036')
        pth.iuv.iuv_verify('61 62 63', result['expected_formatted'], 'IUV-037')
        pth.iuv.iuv_verify('str', result['expected_type'], 'IUV-037')
        pth.iuv.iuv_verify('64 65 66', result['actual_formatted'], 'IUV-037')
        pth.iuv.iuv_verify('str', result['actual_type'], 'IUV-037')

        # check formatter info
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter['actual_tag'], 'IUV-030')
        pth.iuv.iuv_verify(True, formatter['as_hex'], 'IUV-030')
        pth.iuv.iuv_verify(None, formatter['format'], 'IUV-030')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (str)     : 61 62 63', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (str)     : 64 65 66', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_2_as_hex_str_pass(self):
        pth.proto.protocol('tp-0173', 'test formatter - str with default hex')
        pth.proto.step('as_hex - int - pass')

        fmt = pth.ver.get_formatter()
        fmt.as_hex = True

        pth.ver.verify_equal('abc', 'abc', reqids='MOCK-001', formatter=fmt)

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check str is shown as byte array
        pth.iuv.iuv_verify('PASS', result['result'], 'IUV-021')
        pth.iuv.iuv_verify('61 62 63', result['expected_formatted'], 'IUV-037')
        pth.iuv.iuv_verify('str', result['expected_type'], 'IUV-037')
        pth.iuv.iuv_verify('61 62 63', result['actual_formatted'], 'IUV-037')
        pth.iuv.iuv_verify('str', result['actual_type'], 'IUV-037')

        # check formatter info
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter['actual_tag'], 'IUV-030')
        pth.iuv.iuv_verify(True, formatter['as_hex'], 'IUV-030')
        pth.iuv.iuv_verify(None, formatter['format'], 'IUV-030')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
