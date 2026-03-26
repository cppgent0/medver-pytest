# How to test medver-pytest

## Test process

Run the following in order:

1. **ensure xplat_utils is installed**

    The first time after cloning this project, or for any updates, run:

    ```bash
    zpm xplat-install
    ```

1. **remove out directory**

    This step ensures the output directory has no stale data in it.

    ```bash
    zpm clean       # to clean out directory
    zpm clean full  # to clean out pycaches, coverage, and other temp files
    ```

1. **run do_install**

    This step ensures additional utilities and python modules are installed correctly

    ```bash
    zpm install full   # to install any OS packages and virtualenv
    zpm install sync   # to install virtualenv only
    zpm install fast   # to do a quick check of virtualenv
    zpm install        # same as fast
    ```

    * **Expected**: no warnings or errors

1. **run doxygen**

    This step generates the low-level documentation

    ```bash
    zpm doc      # generate doxygen doc
    zpm check    # check Doxyfile content
    ```

    * **Expected**: out/doxygen.txt is empty, has no warnings or errors
    * **Expected**: the out/(project-name).pdf contains full low-level documentation

1. **run static analysis**

    This step runs various static analysis tests

    ```bash
    zpm lint       # run pylint linter
    zpm lint ruff  # run ruff linter
    ```

    * **Expected**: no warnings or errors

1. **run publish**

    This step ensures the public version matches the current tested version

    ```bash
    # if necessary, update xplat.cfg with a new version string
    zpm publish
    # for development; allow publish if even there are open git operations
    zpm publish allow
    ```

    * **Expected**: no warnings or errors to stdout/stderr
    * **Expected**: Pypi version should be the same the version as in lib/version.json
    * **Expected**: this module's installed version should be the same the version as in lib/version.json

1. **run the project**

    This step ensures sample tests of the module can be run

    ```bash
    zpm doit -k test_0    # run a sample automated test
    zpm doit -k manual    # run a sample manual test
    ```

    * **Expected**: no failures or other warnings, PASSED only
    * **Expected**: out/ver directory is created
    * **Expected**: out/ver/trace.pdf shows SRS-002 and SRS-003 are covered
    * **Expected**: out/ver/trace_report.pdf shows TP-000 was run, 1 step, PASS
    * **Expected**: out/ver/summary.pdf shows only 2 requirements passed, the rest were not tested

1. **run IUV**

    ```bash
    ./do_iuv   # must be done first to clear coverage
    zpm ut

    zpm ut -k test_ut_cfg  # for single UT cases
    ```

    * **Expected**: IUV report shows 100.0% pass
    * **Expected**: IUV requirements summary shows 100.0% Total Tested
    * **Expected**: out/ver/summary.pdf shows all requirements tested and passed
    * **Expected**: out/ver directory is created
    * **Expected**: out/coverage/index.html shows high coverage, typically 98% or better

1. **repeat these steps on the other OS platforms**

    * **Expected**: all OS platforms should behave the same
