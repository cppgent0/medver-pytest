from iuv.nested1.nested2.helper_nested2 import Nested2Helper


# --------------------
# used to test location of calls when using nested calls to pth.ver.verify*()
class Nested3Helper:
    # --------------------
    def test_pass(self, pth):
        helper2 = Nested2Helper()
        helper2.test_pass(pth)

    # --------------------
    def test_fail(self, pth):
        helper2 = Nested2Helper()
        helper2.test_fail(pth)
