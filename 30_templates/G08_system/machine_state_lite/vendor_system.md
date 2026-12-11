# Vendor-specific implementation notes – machine_state_lite

The example uses seven one-hot state bits and a `StateCode` INT for the HMI. The `StartReady`/`StopDone` inputs must be connected to actual feedback from the sequence layer. Integration must preserve the priority of `Abort`/`StopOK`, timeout, stop, and then other commands, as well as the top-to-bottom network order.

## Mitsubishi FX3U

- X/Y are I/O relays and M are auxiliary relays; the M latch area may be configurable depending on the CPU (`42ccf0ec3a21`, pp.90, 95). Use M0–M23 for edge/transition target bits and T0/T1 for watchdogs; Timer T has different time bases depending on its number (`42ccf0ec3a21`, p.100). Confirm 3000/4000 ms when loading the actual project.
- NO/NC contact networks, series/parallel connections use the `LD`, `LDI`, `AND`, `ANI`, `OR`, `ORI` instructions and branch-combination instruction groups (`42ccf0ec3a21`, pp.185–193). `SET`/`RST` are used for state bits (`42ccf0ec3a21`, pp.216–218). Keep Reset rungs before Set rungs in IR order to preserve one-hot behavior during a transition scan.
- The state machine can be redesigned using step relays S and step ladder `STL`/`RET`, with documented step initialization and transition procedures (`42ccf0ec3a21`, pp.75, 764, 788). The current template uses one-hot M bits to maintain ST/IL equivalence and avoid dependence on the STL block in the IR source.
- When a CPU-specific startup pulse is required, the manual lists M8002 under monitor and initial pulse (`42ccf0ec3a21`, p.867). The template derives `Stopped` from the complement of the other six bits to identify cold start. Switching to latch or warm-restart behavior requires redesigning and retesting the initialization policy.

## Mitsubishi FX5

FX5 provides `SET`/`RST` and describes the effect when the same destination is set and reset in one scan (`31932c6bc71b`, p.45). FX5 also supports step ladder and SFC steps in the corresponding instruction chapters (`31932c6bc71b`, pp.95, 961–962). Preserve the order of networks generated from the IR and recheck priority among `ToAborted`, `ToStopped`, timeout, and feedback. Address mapping for M/T/Y on a specific FX5 model: **no source in the repository is sufficient for this bench configuration**.

## Siemens S7-1200

Store state bits and edge memory in a DB with the nonretentive attribute. The S7-1200 allows retain configuration for M/DB memory (`2858fe1bb0a9`, pp.81–82). The documentation describes `S`/`R` networks and `RS`/`SR` latches with different priorities (`2858fe1bb0a9`, pp.196–197). You can implement separate networks in IR order or use a CASE SCL implementation with equivalent behavior, then recheck one-hot, StateCode, and RunEnable on the target. Actual I/O address mapping, timer time base, and HMI mapping for the CPU: **no source in the repository confirms the specific project**.

## CODESYS / IEC 61131-3

IEC 61131-3 describes `SR` and `RS` with two latch priority options and standard TON (`63b123cc9026`, pp.38, 40). Implementing six latched bits with derived `Stopped`, or using enum/CASE when writing manually, must preserve the same state-transition contract. The `program.plcopen.xml` file is an export artifact for import into an IEC system. Actual CODESYS version, retain settings, and I/O mapping: **no source in the repository confirms these details**, so build and verify them separately.

## Veichi VC

Veichi VC documentation describes M bits and S step relays, including STL programming (`8d9225e42bea`, pp.51, 85). You can use seven state bits or rebuild with step S, but must compare sequence and timeout behavior with the IR. Instructions, timer numbers, latch policy, and mapping for the target VC model: **no source in the repository is available**.

## PackML

The names `Stopped`, `Idle`, `Starting`, `Execute`, `Stopping`, `Aborted`, `Held` are used to describe a simplified state machine. **PackML is a conceptual reference only; no source in the repository is available** for the PackML standard. Do not label the template as PackML-compliant. The template does not replace machine safety procedures or hardware E-Stop.
