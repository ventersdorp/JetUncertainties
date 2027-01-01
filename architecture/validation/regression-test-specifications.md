# Regression test specifications

Baseline: bf6ab05c997284cf82d651a204b71d3e69ca5487

Approved D016. Specifications only; no executable tests or results. P1 initial verification, P2 secondary. Confirm API contracts, deterministic fixtures and compatible ATLAS release before execution.

## RT001 (F005, P1)

Preconditions: Initialised group with deterministic nonzero components.

Procedure: Copy and compare evaluation and scale-variable lookup.

Expected: Equivalent values and lookup.

Instrumentation: C++ deterministic fixture.

Status: not executed.

## RT002 (F005, P1)

Preconditions: Parent with nonzero subgroup.

Procedure: Copy and compare hierarchy and evaluation.

Expected: All subgroup contributions preserved.

Instrumentation: C++ deterministic fixture.

Status: not executed.

## RT003 (F007, P2)

Preconditions: Synthetic A-parent-B and B-parent-A configuration.

Procedure: Initialise in isolated process with timeout.

Expected: Reject cycle safely.

Instrumentation: Timeout and sanitizers.

Status: not executed.

## RT004 (F007, P1)

Preconditions: Configuration fails after partial group assembly.

Procedure: Initialise then destroy failed instance.

Expected: Release each allocation once.

Instrumentation: ASan and LSan.

Status: not executed.

## RT005 (F008, P1)

Preconditions: Initialised tool with non-null validity histogram.

Procedure: Copy; destroy either instance; exercise survivor; destroy survivor; repeat reversed.

Expected: Independent safe lifetimes.

Instrumentation: ASan.

Status: not executed.

## RT006 (F009, P1)

Preconditions: Supported nondefault energy scale and combined mass configuration.

Procedure: Copy and compare observable configuration and correction outputs.

Expected: Equivalent outputs.

Instrumentation: Numerical fixture.

Status: not executed.

## RT007 (F009, P2)

Preconditions: Uninitialised tool.

Procedure: Copy if contract permits.

Expected: Safe copy or explicit prohibition.

Instrumentation: ASan and UBSan.

Status: not executed.

## RT008 (F010, P1)

Preconditions: Initialised smearing tool and deterministic jets.

Procedure: Compare fresh nominal with nonnominal then nominal correction.

Expected: No residual systematic effect.

Instrumentation: Integration fixture.

Status: not executed.

## RT009 (F011, P1)

Preconditions: Initialised validity histogram.

Procedure: Copy; destroy original; evaluate copy.

Expected: Independent correct validity.

Instrumentation: ASan and ROOT fixture.

Status: not executed.

## RT010 (F011, P2)

Preconditions: Uninitialised validity histogram.

Procedure: Copy if contract permits.

Expected: Safe copy or explicit prohibition.

Instrumentation: ASan and UBSan.

Status: not executed.

## RT011 (F005)
Copy combined-mass component with deterministic nonzero group contributions; compare original and copy. Expected equivalent output.

## RT012 (F012)
Configure two instances with different truth-label names; evaluate in both orders in separate processes. Expected instance-specific results independent of order.

## RT013 (F013)
Evaluate zero, negative and non-finite mass-to-energy ratios. Expected documented safe rejection or finite defined output; confirm contract.

## RT014 (F014)
Test configured tagging-region restrictions after confirming supported scientific requirements. Oracle pending.

All four specifications are unexecuted.

## RT015 (F015)

Construct a supported deterministic configuration with zero uncertainty for at least one jet. Evaluate correlation and inspect output for non-finite values. Confirm the intended zero-variance contract before asserting rejection or a defined sentinel. Status: not executed.
