# TODO

#### hi:

* bug: if git cherry -v fails, no warnings. Abort instead sys.exit(1)
    * check and fail other git commands.

* bug: Summary PDF missing Manual Requirements, Manual & Auto, Automated

* manual: fix flashing dlg box

* IUV:
    * iuv: manual_step: add iuv
    * iuv: manual_verify: add iuv
    * iuv: shared storage
    * add UTs as necessary to ensure coverage is 98% or better (currently 85%)

* feature: in trace.pdf: track to top level script e.g. test_tp002
  TP-001 pom_gui.py(298)
  TP-002 test_tp002_gui_basal_limits.py(56)

* feature: handle aborts better
* add to report (see handling in manual Abort button)
* for a protocol result, currently Pass/Fail/Not Run. Add Abort to indicate it was
  run but was neither a pass/fail.

* feature: add more manual test:
    * add manual_verify_numeric_eq(), _lt() etc
        * Has expected value as a parameter.

    ```text
    -- other common fields here --
    Text description- how to gather number
    Numeric text value - number to verify. Entered by tester.
    Text result - "PASS" or "FAIL".
    Btn next - disabled if number not entered.
    ```

    * add manual_verify_value()
        * _eq()
        * _ne()
        * _oneof()

    ```text
    other common fields here
    Text description-how to gather value
    Text value - string to verify.
    Text result- "PASS" or "FAIL"
    Btn next - disabled if value not entered
    ```

* feature: add verify_stddev()

#### med

* generate full html
* generate markdown

* bug: srs.json fails to load, throws excp; should be controlled recovery
  File "medver_pytest\lib\requirements.py", line 158, in fast_load
  return json.loads(cleanj)

* feature: print protocol step to stdout
* feature: possible to put reqmt desc in each step? i.e. not just at the end of the table
* feature: add sub-steps

#### lo:

* dev: add type checks everywhere
* feature: add dir roll class

* dev: use json content in cfg.json to create a default formatter
* dev: storage: read protocols.json, replace with ResultsSummary objects

* feature: add more storage types:
    * storage & cfg: db: mysql; publish to database
    * storage & cfg: db: mongodb; publish to database
    * storage & cfg: ftp: publish to remote dir
    * gen report from mongodb table
    * gen report from mysql table
    * web front end to mongodb table
