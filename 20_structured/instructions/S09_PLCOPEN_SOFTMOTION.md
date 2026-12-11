# S09 · PLCopen Motion and CODESYS SoftMotion

Package 3 adds 40 records. 38 are from PLCopen Motion Part 1 v2.0 and 2 are from Part 4 v2.0. Together with the 7 status-reading items from S08, the Motion group contains 47 records. Phase 5.1 has 131 records in total, comprising 84 IEC/ST items and 47 Motion items.

| Scope | Document and physical pages |
|---|---|
| Power, homing, stopping, motion, profile, and override | Part 1, `adac5d8d5f77`, pp.29–64 |
| Parameters, I/O, reset, electronic cam, and trigger | Part 1, `adac5d8d5f77`, pp.66–87. The status-reading items on pp.73–79 were already included in S08. |
| Cam, gearing, phasing, and combining two masters | Part 1, `adac5d8d5f77`, pp.90–105 |
| Axis-group state transitions | Part 4, `a0b1e688e7c6`, pp.48–49 |

The JSON records follow the pin tables of the source version and mark extended pins with E. The ST skeletons and LD box diagrams use symbolic parameters. The `Active` field appears only in the `MC_HaltSuperimposed` figure on p.44, so it is not added to the signature from the pin table.

### SoftMotion Cross-Check

The cross-check prioritizes the CODESYS `SM3_Basic 4.17.0.0` documentation. If the project uses another version, use the actual declaration in Library Manager as the reference. [SM3_Basic 4.17.0.0 index](https://content.helpme-codesys.com/en/libs/SM3_Basic/4.17.0.0/SM3_Basic/fld-SM3_Basic.html)

| Function block | Items to verify before migration |
|---|---|
| MC_Power | PLCopen Part 1 uses Enable to request power. In SoftMotion, Enable allows the FB to execute, while bRegulatorOn and bDriveStart control the power stage and quick-stop state. SoftMotion Status indicates that the axis is ready to run. [MC_Power](https://content.helpme-codesys.com/en/libs/SM3_Basic/4.17.0.0/SM3_Basic/POUs/AdministrativeConfiguration/MC_Power.html) |
| MC_Home | SoftMotion uses AXIS_REF_SM3 and an LREAL Position. The homing sequence depends on the drive and axis parameters. [MC_Home](https://content.helpme-codesys.com/en/libs/SM3_Basic/4.17.0.0/SM3_Basic/POUs/Movement/MC_Home.html) |
| MC_Stop / MC_Halt | For MC_Stop, reaching zero velocity sets Done, and the axis leaves Stopping only when Done is TRUE and Execute is LOW. MC_Halt can be overridden by a new command. The SoftMotion 4.17 MC_Halt pin table does not list BufferMode/Active as the PLCopen table does. Deceleration/Jerk are LREAL. [MC_Stop](https://content.helpme-codesys.com/en/libs/SM3_Basic/4.17.0.0/SM3_Basic/POUs/Movement/MC_Stop.html), [MC_Halt](https://content.helpme-codesys.com/en/libs/SM3_Basic/4.17.0.0/SM3_Basic/POUs/Movement/MC_Halt.html) |
| MC_MoveAbsolute / Relative / Velocity | Check AXIS_REF_SM3, LREAL motion parameters, and the SMC_ERROR ErrorID type. Direction in MoveAbsolute selects the path for a modulo axis. For MoveVelocity, InVelocity indicates that the target velocity has been reached for the first time. [MoveAbsolute](https://content.helpme-codesys.com/en/libs/SM3_Basic/4.17.0.0/SM3_Basic/POUs/Movement/MC_MoveAbsolute.html), [MoveRelative](https://content.helpme-codesys.com/en/libs/SM3_Basic/4.17.0.0/SM3_Basic/POUs/Movement/MC_MoveRelative.html), [MoveVelocity](https://content.helpme-codesys.com/en/libs/SM3_Basic/4.17.0.0/SM3_Basic/POUs/Movement/MC_MoveVelocity.html) |
| MoveContinuousAbsolute / Relative | Names in SM3_Basic use the SMC_ prefix. Compare EndVelocity, direction, and the InEndVelocity condition for the applicable version. [SM3_Basic index](https://content.helpme-codesys.com/en/libs/SM3_Basic/4.17.0.0/SM3_Basic/fld-SM3_Basic.html) |
| MC_GearIn / GearOut | SoftMotion GearIn declares RatioDenominator as UDINT instead of UINT in the PLCopen table. Call the master's FB before GearIn. SoftMotion GearOut may maintain the final velocity when there is no subsequent command. [GearIn](https://content.helpme-codesys.com/en/libs/SM3_Basic/4.17.0.0/SM3_Basic/POUs/Movement/MasterSlave/MC_GearIn.html), [GearOut](https://content.helpme-codesys.com/en/libs/SM3_Basic/4.17.0.0/SM3_Basic/POUs/Movement/MasterSlave/MC_GearOut.html) |
| MC_CamIn | Check StartMode, cam engagement mode, and the CamTableID pin type. SoftMotion uses LREAL for offset/scaling, requires a non-zero factor, and requires the master's FB to be called before CamIn. [MC_CamIn](https://content.helpme-codesys.com/en/libs/SM3_Basic/4.17.0.0/SM3_Basic/POUs/Movement/MasterSlave/MC_CamIn.html) |
| Phasing | CODESYS states that MC_Phasing can cancel the slave's current motion. PLCopen PhasingAbsolute/Relative superimpose a phase change on the current motion. [MC_Phasing](https://content.helpme-codesys.com/en/libs/SM3_Basic/4.17.0.0/SM3_Basic/POUs/Movement/MasterSlave/MC_Phasing.html) |
| GroupEnable / GroupDisable | These two records follow PLCopen Coordinated Motion Part 4 v2.0. Equivalent mappings in SM3_Basic 4.17.0.0 have not been confirmed. Check the project's group-control library before migration. |

The SoftMotion interface documentation requires blocks using `AXIS_REF_SM3` to be called in the corresponding drive bus task. Verify the task, axis state, and handling of Done, Busy, Error, and CommandAborted before using the examples. [AXIS_REF_SM3](https://content.helpme-codesys.com/en/libs/SM3_Basic/Current/SM3_Basic/DriveInterface/AXIS_REF/AXIS_REF_SM3.html)

S09 package validation covers the schema, unique keys, source pages/hashes, and PDF image cross-checks for 4 of 40 samples. The sample report is in `tracking/s09_review_sample.json`. No IDE or PLC execution testing has been performed.
