# 3. HAZOP methodology

![workflow](../figures/hazop_workflow.png)

* Method: IEC 61882 / IS 15656 guide-word HAZOP, recorded in the Egbin / BPCL-Piyala style worksheet columns plus risk ranking
  (Node, guide word, parameter, deviation, causes, consequences, safeguards, S, L, risk, recommendation, residual risk, hazard category).
* **Guide words**: NO, MORE, LESS, REVERSE, AS WELL AS, OTHER THAN (+ PART OF / EARLY / LATE where relevant) applied to flow, pressure, temperature, level, composition and special parameters (dust, ignition source, headspace, leak, static, utilities).
* **Nodes** (11): see `Nodes` sheet and P&ID-01 … 07. Not every guide word x parameter pair is credible - only credible deviations are recorded (92), as the HAZOP training guide recommends.
* **Risk**: S (1-5) x L (1-5). Low 1-4, Medium 5-9, High 10-14, Very High 15-25. Initial risk counts design safeguards; residual risk assumes the recommendation is implemented.
* **LOPA**: 8 highest scenarios, giving the required risk-reduction class for 16 safety instrumented functions plus one permissive (PERM-01) (`LOPA`, `SIF_List` sheets).
* **Consequence screening**: pool fire, flash fire, headspace deflagration (`consequence/`), ALOHA to be run with `consequence/aloha_input_sheet.md`.
* Honest scope: single-analyst **desktop** study of a **conceptual** design. Safeguards are *design-intent* safeguards (the plant does not exist). A real study needs a facilitated multidisciplinary team (process, operations, maintenance, instrumentation, EHS).
