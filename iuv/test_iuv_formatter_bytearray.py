import unittest

from src.medver_pytest import pth, services


# -------------------
class TestFormatterBytearray(unittest.TestCase):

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
    def test_1_no_formatting_bytearray_fail(self):
        pth.proto.protocol('tp-0110', 'test the formatter with no formatting')
        pth.proto.step('normal - bytearray - fail')

        pth.ver.verify_equal(bytearray(b'\x01\x02'), bytearray(b'\x01\x00'), reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has bytearray format
        pth.iuv.iuv_verify('FAIL', result['result'], 'IUV-036')
        pth.iuv.iuv_verify(str(bytearray(b'\x01\x02')), result['expected_formatted'], 'IUV-028')
        pth.iuv.iuv_verify('bytearray', result['expected_type'], 'IUV-028')
        pth.iuv.iuv_verify(str(bytearray(b'\x01\x00')), result['actual_formatted'], 'IUV-028')
        pth.iuv.iuv_verify('bytearray', result['actual_type'], 'IUV-028')

        # check formatter is None
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter, 'IUV-022')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (bytearray): bytearray(b\'\\x01\\x02\')', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (bytearray): bytearray(b\'\\x01\\x00\')', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_1_no_formatting_bytearray_pass(self):
        pth.proto.protocol('tp-0111', 'test the formatter with no formatting')
        pth.proto.step('normal - bytearray - pass')

        pth.ver.verify_equal(bytearray(b'\x01\x02'), bytearray(b'\x01\x02'), reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has bytearray format
        pth.iuv.iuv_verify('PASS', result['result'], 'IUV-021')
        pth.iuv.iuv_verify(str(bytearray(b'\x01\x02')), result['expected_formatted'], 'IUV-028')
        pth.iuv.iuv_verify('bytearray', result['expected_type'], 'IUV-028')
        pth.iuv.iuv_verify(str(bytearray(b'\x01\x02')), result['actual_formatted'], 'IUV-028')
        pth.iuv.iuv_verify('bytearray', result['actual_type'], 'IUV-028')

        # check formatter is None
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter, 'IUV-022')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')

    # --------------------
    def test_2_as_hex_bytearray_fail(self):
        pth.proto.protocol('tp-0112', 'test the formatter with default hex')
        pth.proto.step('as_hex - bytearray - fail')

        fmt = pth.ver.get_formatter()
        fmt.as_hex = True

        bstr1 = bytearray(b'\x01\x02\x03\x04\x05\x06\x07\x08\x09\x0A\x0B\x0C\x0D\x0E\x0F\x10')
        bstr2 = bytearray(b'\x01\x0A\x03\x04\x05\x06\x07\x08\x09\x0A\x0B\x0C\x0D\x0E\x0F\x10')
        pth.ver.verify_equal(bstr1, bstr2, reqids='MOCK-001', formatter=fmt)

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has hex format
        pth.iuv.iuv_verify('FAIL', result['result'], 'IUV-036')
        pth.iuv.iuv_verify('01 02 03 04 05 06 07 08\n09 0A 0B 0C 0D 0E 0F 10', result['expected_formatted'], 'IUV-032')
        pth.iuv.iuv_verify('bytearray', result['expected_type'], 'IUV-032')
        pth.iuv.iuv_verify('01 0A 03 04 05 06 07 08\n09 0A 0B 0C 0D 0E 0F 10', result['actual_formatted'], 'IUV-032')
        pth.iuv.iuv_verify('bytearray', result['actual_type'], 'IUV-032')

        # check formatter info
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter['actual_tag'], 'IUV-030')
        pth.iuv.iuv_verify(True, formatter['as_hex'], 'IUV-030')
        pth.iuv.iuv_verify(None, formatter['format'], 'IUV-030')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (bytearray): 01 02 03 04 05 06 07 08\n09 0A 0B 0C 0D 0E 0F 10',
                           pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (bytearray): 01 0A 03 04 05 06 07 08\n09 0A 0B 0C 0D 0E 0F 10',
                           pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_2_as_hex_bytearray_pass(self):
        pth.proto.protocol('tp-0113', 'test the formatter with default hex')
        pth.proto.step('as_hex - bytearray - pass')

        fmt = pth.ver.get_formatter()
        fmt.as_hex = True

        bstr = bytearray(b'\x01\x02\x03\x04\x05\x06\x07\x08\x09\x0A\x0B\x0C\x0D\x0E\x0F\x10')
        pth.ver.verify_equal(bstr, bstr, reqids='MOCK-001', formatter=fmt)

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has hex format
        pth.iuv.iuv_verify('PASS', result['result'], 'IUV-021')
        pth.iuv.iuv_verify('01 02 03 04 05 06 07 08\n09 0A 0B 0C 0D 0E 0F 10', result['expected_formatted'], 'IUV-032')
        pth.iuv.iuv_verify('bytearray', result['expected_type'], 'IUV-032')
        pth.iuv.iuv_verify('01 02 03 04 05 06 07 08\n09 0A 0B 0C 0D 0E 0F 10', result['actual_formatted'], 'IUV-032')
        pth.iuv.iuv_verify('bytearray', result['actual_type'], 'IUV-032')

        # check formatter info
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter['actual_tag'], 'IUV-030')
        pth.iuv.iuv_verify(True, formatter['as_hex'], 'IUV-030')
        pth.iuv.iuv_verify(None, formatter['format'], 'IUV-030')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
