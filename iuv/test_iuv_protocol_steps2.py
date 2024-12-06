import unittest

from src.medver_pytest import pth, services


# -------------------
class TestProtocolSteps2(unittest.TestCase):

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

        # protocol.json: has 1 entry for tp-0002
        proto = pth.iuv.data.load_protocol()
        protoid = 'TP-0002'
        pth.iuv.iuv_verify(1, len(proto.keys()), 'IUV-013')
        pth.iuv.iuv_verify(True, protoid in proto.keys(), 'IUV-013')
        pth.iuv.iuv_verify('TP-0002', proto[protoid]['proto_id'], 'IUV-013')
        pth.iuv.iuv_verify('iuv: test description', proto[protoid]['desc'], 'IUV-013')
        pth.iuv.iuv_verify(True, 'location' in proto[protoid], 'IUV-013')
        pth.iuv.iuv_verify('automated', proto[protoid]['executed_by'], 'IUV-013')
        pth.iuv.iuv_verify(True, 'start_date' in proto[protoid], 'IUV-013')
        pth.iuv.iuv_verify('N/A', proto[protoid]['dut_version'], 'IUV-013')
        pth.iuv.iuv_verify('N/A', proto[protoid]['dut_serialno'], 'IUV-013')
        pth.iuv.iuv_verify([], proto[protoid]['objectives'], 'IUV-013')
        pth.iuv.iuv_verify([], proto[protoid]['preconditions'], 'IUV-013')
        pth.iuv.iuv_verify([], proto[protoid]['deviations'], 'IUV-013')

        pth.iuv.iuv_verify(2, len(proto[protoid]['steps']), 'IUV-013')

        stepno = 0
        step = proto[protoid]['steps'][stepno]
        pth.iuv.iuv_verify('step1', step['desc'], 'IUV-013')
        pth.iuv.iuv_verify(True, 'dts' in step, 'IUV-013')
        pth.iuv.iuv_verify([], step['comments'], 'IUV-013')
        pth.iuv.iuv_verify([], step['results'], 'IUV-013')

        stepno += 1
        step = proto[protoid]['steps'][stepno]
        pth.iuv.iuv_verify('step2', step['desc'], 'IUV-013')
        pth.iuv.iuv_verify(True, 'dts' in step, 'IUV-013')
        pth.iuv.iuv_verify([], step['comments'], 'IUV-013')
        pth.iuv.iuv_verify([], step['results'], 'IUV-013')

        stepno += 1
        pth.iuv.iuv_verify(stepno, len(proto[protoid]['steps']), 'IUV-013')

        # ensure trace is empty
        j = pth.iuv.data.load_trace()
        pth.iuv.iuv_verify({}, j, 'IUV-013')

        # ensure summary is empty (no verify() calls)
        j = pth.iuv.data.load_summary()
        pth.iuv.iuv_verify({'reqids': {}, 'protoids': {}}, j, 'IUV-013')

    # --------------------
    def test_proto_steps2(self):
        pth.proto.protocol('tp-0002', 'iuv: test description')
        act_proto = pth.proto.iuv_get_protocol()

        # check steps is empty
        pth.iuv.iuv_verify([], act_proto['steps'], 'IUV-010')

        # add a step
        pth.proto.step('step1')

        # check 1 step has been added
        pth.iuv.iuv_verify(1, len(act_proto['steps']), 'IUV-010')

        # check step description is correct
        pth.iuv.iuv_verify('step1', act_proto['steps'][0]['desc'], 'IUV-011')

        # check no results for this step yet
        pth.iuv.iuv_verify([], act_proto['steps'][0]['results'], 'IUV-011')

        # add another step
        pth.proto.step('step2')

        # check 2 steps have been added
        pth.iuv.iuv_verify(2, len(act_proto['steps']), 'IUV-012')

        # check step1 description is correct
        pth.iuv.iuv_verify('step1', act_proto['steps'][0]['desc'], 'IUV-012')

        # check no results for this step yet
        pth.iuv.iuv_verify([], act_proto['steps'][0]['results'], 'IUV-011')

        # check step2 description is correct
        pth.iuv.iuv_verify('step2', act_proto['steps'][1]['desc'], 'IUV-011')

        # check no results for this step yet
        pth.iuv.iuv_verify([], act_proto['steps'][1]['results'], 'IUV-011')

        data = pth.iuv.svc.summary.iuv_get_summary()
        pth.iuv.iuv_verify({'reqids': {}, 'protoids': {}}, data, 'IUV-013')

        data = pth.iuv.svc.trace.iuv_get_trace()
        pth.iuv.iuv_verify({}, data, 'IUV-013')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
