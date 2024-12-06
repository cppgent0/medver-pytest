import unittest

from src.medver_pytest import pth, services


# -------------------
class TestProtocolStepsWithResults(unittest.TestCase):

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
    def tearDownClass(cls):  # pylint: disable=too-many-statements
        pth.term()

        pth.iuv.iuv_verify(0, len(pth.iuv.logger_lines), 'IUV-015')
        pth.iuv.iuv_verify(False, pth.iuv.abort_called, 'IUV-014')

        # everything should be saved at this point
        pth.iuv.iuv_verify(False, pth.iuv.svc.proto.iuv_get_dirty(), 'IUV-013')
        pth.iuv.iuv_verify(False, pth.iuv.svc.trace.iuv_get_dirty(), 'IUV-013')
        pth.iuv.iuv_verify(False, pth.iuv.svc.summary.iuv_get_dirty(), 'IUV-013')

        # protocol.json: has 1 entry for tp-0003
        proto = pth.iuv.data.load_protocol()
        protoid = 'TP-0003'
        pth.iuv.iuv_verify(1, len(proto.keys()), 'IUV-013')
        pth.iuv.iuv_verify(True, protoid in proto.keys(), 'IUV-013')
        pth.iuv.iuv_verify(protoid, proto[protoid]['proto_id'], 'IUV-013')
        pth.iuv.iuv_verify('iuv: test steps with results', proto[protoid]['desc'], 'IUV-013')
        pth.iuv.iuv_verify(True, proto[protoid]['location'].startswith('test_iuv_protocol_steps_with_results'),
                           'IUV-013')
        pth.iuv.iuv_verify('automated', proto[protoid]['executed_by'], 'IUV-013')
        pth.iuv.iuv_verify(True, 'start_date' in proto[protoid], 'IUV-013')
        pth.iuv.iuv_verify('N/A', proto[protoid]['dut_version'], 'IUV-013')
        pth.iuv.iuv_verify('N/A', proto[protoid]['dut_serialno'], 'IUV-013')
        pth.iuv.iuv_verify([], proto[protoid]['objectives'], 'IUV-013')
        pth.iuv.iuv_verify([], proto[protoid]['preconditions'], 'IUV-013')
        pth.iuv.iuv_verify([], proto[protoid]['deviations'], 'IUV-013')

        pth.iuv.iuv_verify(1, len(proto[protoid]['steps']), 'IUV-013')

        stepno = 0
        step = proto[protoid]['steps'][stepno]
        pth.iuv.iuv_verify('do pass & fail result', step['desc'], 'IUV-013')
        pth.iuv.iuv_verify(True, 'dts' in step, 'IUV-013')
        pth.iuv.iuv_verify([], step['comments'], 'IUV-013')

        pth.iuv.iuv_verify(2, len(step['results']), 'IUV-013')
        resultno = 0
        result = step['results'][resultno]
        pth.iuv.iuv_verify('PASS', result['result'], 'IUV-013')
        pth.iuv.iuv_verify('1', result['actual'], 'IUV-013')
        pth.iuv.iuv_verify('int', result['actual_type'], 'IUV-013')
        pth.iuv.iuv_verify('1', result['actual_formatted'], 'IUV-013')
        pth.iuv.iuv_verify('1', result['expected'], 'IUV-013')
        pth.iuv.iuv_verify('int', result['expected_type'], 'IUV-013')
        pth.iuv.iuv_verify('1', result['expected_formatted'], 'IUV-013')
        pth.iuv.iuv_verify({'MOCK-002': 1}, result['reqids'], 'IUV-013')
        pth.iuv.iuv_verify(True, result['location'].startswith('test_iuv_protocol_steps_with_results'), 'IUV-013')
        pth.iuv.iuv_verify(None, result['formatter'], 'IUV-013')

        resultno += 1
        result = step['results'][resultno]
        pth.iuv.iuv_verify('FAIL', result['result'], 'IUV-013')
        pth.iuv.iuv_verify('2', result['actual'], 'IUV-013')
        pth.iuv.iuv_verify('int', result['actual_type'], 'IUV-013')
        pth.iuv.iuv_verify('2', result['actual_formatted'], 'IUV-013')
        pth.iuv.iuv_verify('1', result['expected'], 'IUV-013')
        pth.iuv.iuv_verify('int', result['expected_type'], 'IUV-013')
        pth.iuv.iuv_verify('1', result['expected_formatted'], 'IUV-013')
        pth.iuv.iuv_verify({'MOCK-002': 1}, result['reqids'], 'IUV-013')
        pth.iuv.iuv_verify(True, result['location'].startswith('test_iuv_protocol_steps_with_results'), 'IUV-013')
        pth.iuv.iuv_verify(None, result['formatter'], 'IUV-013')

        resultno += 1
        pth.iuv.iuv_verify(resultno, len(step['results']), 'IUV-013')

        stepno += 1
        pth.iuv.iuv_verify(stepno, len(proto[protoid]['steps']), 'IUV-013')

        # check summary
        data = pth.iuv.data.load_summary()
        reqids = data['reqids']
        pth.iuv.iuv_verify(1, len(reqids), 'IUV-013')
        pth.iuv.iuv_verify(True, 'MOCK-002' in reqids.keys(), 'IUV-013')
        reqinfo = reqids['MOCK-002']
        pth.iuv.iuv_verify(2, reqinfo['count'], 'IUV-013')
        pth.iuv.iuv_verify('FAIL', reqinfo['result'], 'IUV-013')

        protoids = data['protoids']
        pth.iuv.iuv_verify(1, len(protoids), 'IUV-013')
        pth.iuv.iuv_verify(True, 'TP-0003' in protoids.keys(), 'IUV-013')
        protinfo = protoids['TP-0003']
        pth.iuv.iuv_verify(2, protinfo['count'], 'IUV-013')
        pth.iuv.iuv_verify('FAIL', protinfo['result'], 'IUV-013')

        # check trace
        data = pth.iuv.data.load_trace()
        pth.iuv.iuv_verify(1, len(data.keys()), 'IUV-013')
        pth.iuv.iuv_verify(True, 'MOCK-002' in data.keys(), 'IUV-013')
        reqinfo = data['MOCK-002']
        pth.iuv.iuv_verify(2, len(reqinfo), 'IUV-013')

        i = 0
        pth.iuv.iuv_verify(protoid, reqinfo[i]['proto_id'], 'IUV-013')
        pth.iuv.iuv_verify(True, reqinfo[i]['proto_info'].startswith('test_iuv_protocol_steps_with_results'), 'IUV-013')

        i += 1
        pth.iuv.iuv_verify(protoid, reqinfo[i]['proto_id'], 'IUV-013')
        pth.iuv.iuv_verify(True, reqinfo[i]['proto_info'].startswith('test_iuv_protocol_steps_with_results'), 'IUV-013')

        i += 1
        pth.iuv.iuv_verify(i, len(reqinfo), 'IUV-013')

    # --------------------
    def test_protocol_steps_with_results(self):
        # set the current protocol
        desc = 'iuv: test steps with results'
        pth.proto.protocol('tp-0003', desc)
        pth.proto.step('do pass & fail result')
        pth.ver.verify_equal(1, 1, reqids='MOCK-002')
        pth.ver.verify_equal(1, 2, reqids='MOCK-002')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (int)     : 1', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (int)     : 2', pth.iuv.stdout_lines[1], 'IUV-061')
