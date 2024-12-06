import unittest

from src.medver_pytest import pth, services


# -------------------
class TestProtocolSteps0(unittest.TestCase):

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
        pth.iuv.iuv_verify(False, pth.iuv.svc.proto.iuv_get_dirty(), 'IUV-013')
        pth.iuv.iuv_verify(False, pth.iuv.svc.trace.iuv_get_dirty(), 'IUV-013')
        pth.iuv.iuv_verify(False, pth.iuv.svc.summary.iuv_get_dirty(), 'IUV-013')

        # protocol.json: has 1 entry for tp-0001
        protoid = 'TP-0001'
        data = pth.iuv.data.load_protocol()
        pth.iuv.iuv_verify(1, len(data.keys()), 'IUV-013')
        pth.iuv.iuv_verify(True, protoid in data.keys(), 'IUV-013')
        pth.iuv.iuv_verify(protoid, data[protoid]['proto_id'], 'IUV-013')
        pth.iuv.iuv_verify('iuv: test no steps', data[protoid]['desc'], 'IUV-013')
        pth.iuv.iuv_verify(True, data[protoid]['location'].startswith('test_iuv_protocol_steps0'), 'IUV-013')
        pth.iuv.iuv_verify('automated', data[protoid]['executed_by'], 'IUV-013')
        pth.iuv.iuv_verify(True, 'start_date' in data[protoid], 'IUV-013')
        pth.iuv.iuv_verify('N/A', data[protoid]['dut_version'], 'IUV-013')
        pth.iuv.iuv_verify('N/A', data[protoid]['dut_serialno'], 'IUV-013')
        pth.iuv.iuv_verify([], data[protoid]['objectives'], 'IUV-013')
        pth.iuv.iuv_verify([], data[protoid]['preconditions'], 'IUV-013')
        pth.iuv.iuv_verify([], data[protoid]['deviations'], 'IUV-013')
        pth.iuv.iuv_verify([], data[protoid]['steps'], 'IUV-013')

        # ensure trace is empty
        data = pth.iuv.data.load_trace()
        pth.iuv.iuv_verify({}, data, 'IUV-013')

        # ensure summary is empty (no verify() calls)
        data = pth.iuv.data.load_summary()
        pth.iuv.iuv_verify({'reqids': {}, 'protoids': {}}, data, 'IUV-013')

    # --------------------
    def test_protocol_steps0(self):
        # set the current protocol
        desc = 'iuv: test no steps'
        pth.proto.protocol('tp-0001', desc)

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
