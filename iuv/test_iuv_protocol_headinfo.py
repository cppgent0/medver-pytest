import unittest

from src.medver_pytest import pth, services


# -------------------
class TestProtocolHeadInfo(unittest.TestCase):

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

        # everything should be saved at this point
        pth.iuv.iuv_verify(False, pth.proto.iuv_get_dirty(), 'IUV-013')
        pth.iuv.iuv_verify(False, pth.iuv.svc.trace.iuv_get_dirty(), 'IUV-013')
        pth.iuv.iuv_verify(False, pth.iuv.svc.summary.iuv_get_dirty(), 'IUV-013')

        protoid = 'TP-0004'
        data = pth.iuv.data.load_protocol()
        pth.iuv.iuv_verify(1, len(data.keys()), 'IUV-013')
        pth.iuv.iuv_verify(True, protoid in data.keys(), 'IUV-013')
        pth.iuv.iuv_verify(protoid, data[protoid]['proto_id'], 'IUV-013')
        pth.iuv.iuv_verify('iuv: test headinfo', data[protoid]['desc'], 'IUV-013')
        pth.iuv.iuv_verify(True, data[protoid]['location'].startswith('test_iuv_protocol_headinfo'), 'IUV-013')
        pth.iuv.iuv_verify('automated', data[protoid]['executed_by'], 'IUV-013')
        pth.iuv.iuv_verify(True, 'start_date' in data[protoid], 'IUV-013')
        pth.iuv.iuv_verify('v99.99.99', data[protoid]['dut_version'], 'IUV-013')
        pth.iuv.iuv_verify('SN9999', data[protoid]['dut_serialno'], 'IUV-013')
        pth.iuv.iuv_verify(['obj1', 'obj2'], data[protoid]['objectives'], 'IUV-013')
        pth.iuv.iuv_verify(['pre1', 'pre2'], data[protoid]['preconditions'], 'IUV-013')
        pth.iuv.iuv_verify(['dev1', 'dev2'], data[protoid]['deviations'], 'IUV-013')
        pth.iuv.iuv_verify([], data[protoid]['steps'], 'IUV-013')

        # ensure trace is empty
        data = pth.iuv.data.load_trace()
        pth.iuv.iuv_verify({}, data, 'IUV-013')

        # ensure summary is empty (no verify() calls)
        data = pth.iuv.data.load_summary()
        pth.iuv.iuv_verify({'reqids': {}, 'protoids': {}}, data, 'IUV-013')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')

    # --------------------
    def test_proto_headinfo(self):
        pth.proto.protocol('tp-0004', 'iuv: test headinfo')

        act_proto = pth.proto.iuv_get_protocol()

        # check no proto info are defined
        pth.iuv.iuv_verify([], act_proto['objectives'], 'IUV-002')
        pth.iuv.iuv_verify([], act_proto['preconditions'], 'IUV-002')
        pth.iuv.iuv_verify([], act_proto['deviations'], 'IUV-002')
        pth.iuv.iuv_verify('N/A', act_proto['dut_version'], 'IUV-002')
        pth.iuv.iuv_verify('N/A', act_proto['dut_serialno'], 'IUV-002')

        # add one each objective, precondition and deviation
        pth.proto.add_objective('obj1')
        pth.proto.add_precondition('pre1')
        # ensure there are multi-item list
        pth.proto.add_deviation('dev1')
        pth.proto.set_dut_version('v99.99.98')
        pth.proto.set_dut_serialno('SN9998')

        # check objectives, preconditions or deviations are saved
        pth.iuv.iuv_verify(['obj1'], act_proto['objectives'], 'IUV-002')
        pth.iuv.iuv_verify(['pre1'], act_proto['preconditions'], 'IUV-002')
        pth.iuv.iuv_verify(['dev1'], act_proto['deviations'], 'IUV-002')
        pth.iuv.iuv_verify('v99.99.98', act_proto['dut_version'], 'IUV-002')
        pth.iuv.iuv_verify('SN9998', act_proto['dut_serialno'], 'IUV-002')

        # add another objective, precondition and deviation
        pth.proto.add_objective('obj2')
        pth.proto.add_precondition('pre2')
        pth.proto.add_deviation('dev2')
        pth.proto.set_dut_version('v99.99.99')
        pth.proto.set_dut_serialno('SN9999')

        # check objectives, preconditions or deviations are saved
        pth.iuv.iuv_verify(['obj1', 'obj2'], act_proto['objectives'], 'IUV-002')
        pth.iuv.iuv_verify(['pre1', 'pre2'], act_proto['preconditions'], 'IUV-002')
        pth.iuv.iuv_verify(['dev1', 'dev2'], act_proto['deviations'], 'IUV-002')
        pth.iuv.iuv_verify('v99.99.99', act_proto['dut_version'], 'IUV-003')
        pth.iuv.iuv_verify('SN9999', act_proto['dut_serialno'], 'IUV-004')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
