from medver_pytest.lib import services


# -------------------
## mock Protocol results object
class MockProtocol:
    # -------------------
    ## initialize
    def __init__(self):
        services.proto = self
        ## holds list of protocol results gathered during UT
        self.ut_results = []

    # -------------------
    ## mock protcol.add_result function
    #
    # @param rs   the result to save
    # @return None
    def add_result(self, rs):
        self.ut_results.append(rs)

    # -------------------
    ## UT only; clear protocol results
    #
    # @return None
    def ut_clear(self):
        self.ut_results = []
