# Vendor integration notes – recipe_edit_validate

The HMI integration layer must maintain the edit data set and bidirectional acknowledgment signals. When `ReadDone` rises for one scan, the HMI can copy `Buffer_Temp`, `Buffer_MixTime`, `Buffer_Speed` to the three corresponding `Edit_*` tags. After operator editing, the HMI issues a `SaveReq` edge only when data is stable. The `EditEnable` authorization condition must be validated at the HMI and in the system access policy.

## Mitsubishi FX3U

The example mapping uses D0–D16 for the interface and D512–D529 for recipe sets. The memory area tables in `doc_id=42ccf0ec3a21`, pp. 91, 133–135 specify D0–D199 as general, D200–D511 as configurable latch and D512–D7999 as fixed latch requiring a battery for retention. Latch parameters and the battery must be checked for the actual CPU (`42ccf0ec3a21`, pp. 46–47, 135). The `initial` section of the IR template is cold initialization, so the actual program must add a first-time initialization flag and avoid overwriting D areas containing retained recipes after restart.

The `V/Z` index modifies device addresses using an index value (`42ccf0ec3a21`, p. 151). The `BMOV` instruction copies a word block, with source, destination and count types documented in `42ccf0ec3a21`, pp. 258–260. File register `R` and file register usage modes are described in `42ccf0ec3a21`, pp. 91, 138–140. Each record can be organized as six words, using offset `(RecipeNo - 1) * 6` in the index after checking 1–3, then using `BMOV` to read/write the record. Before writing, check authorization, machine state and all three limits before executing the block transfer. The IR logic uses `EQ` and `MOVE` branches, so conversion to index/`BMOV` requires checking word sizes and offsets in GX Works before use.

The three `Edit_*` data items include a two-word `DINT`. Do not write a partial record when another value is invalid. If the project uses file register `R` for recipe storage, design a separate mechanism for copying from R to D and back according to CPU configuration (`42ccf0ec3a21`, pp. 138–140, 258–260).

## Mitsubishi FX5

The `BMOV(P)` block transfer instruction with source operand `s`, destination `d`, count `n` is described in `doc_id=31932c6bc71b`, p. 413. The manual also describes index register `Z` management and `ZPUSH/ZPOP` in `31932c6bc71b`, pp. 742–744. A label-based record array can be arranged in the FX5 program with a data transfer layer activated after read/save requests pass validation. Verify `DINT` representation and retained data area configuration on the target CPU. **No source in the library** covers the latch configuration of the FX5 model used in this training rig, so do not blindly apply FX3U latch ranges.

## Siemens S7-1200

Define `Recipe` as a PLC data type containing `Temp : INT`, `MixTime : DINT`, `Speed : INT`, using a recipe array in a DB and an active recipe DB for selected data. Recipe and record transfer guidance is given in `doc_id=2858fe1bb0a9`, pp. 444–452. For editing, the HMI receives read values into a buffer, maintains access authorization, writes the record back when `SaveDone` is valid, then synchronizes with the selected storage mechanism.

`READ_DBL` reads DB data from load memory to work memory and `WRIT_DBL` writes DB data, with status signals for completion monitoring, according to `2858fe1bb0a9`, pp. 482–483. `RecipeExport` provides a mechanism to export recipes to CSV (`2858fe1bb0a9`, p. 448). The adapter layer must wait for success/failure status of extended operations before acknowledging the transaction to the HMI. The `SaveDone` pulse in the IR template indicates only the internal `MOVE` instruction in one scan.

DBs and tags can be assigned the Retain attribute depending on block type and configuration, retentive memory is limited (`2858fe1bb0a9`, pp. 62, 82). `WRIT_DBL` is used to save infrequently changed recipes and flash memory write limits must be considered (`2858fe1bb0a9`, p. 484). For recipes that must survive power loss, clearly define the storage location, durable-write confirmation event and restoration after restart.

## CODESYS / IEC 61131-3

IEC describes `STRUCT` and `ARRAY` in type declarations (`doc_id=63b123cc9026`, pp. 11–12), and `RETAIN` declarations on p. 15. On a CODESYS runtime supporting these types, the `ARRAY[1..3] OF TRecipe` array can be stored directly, limits checked against a temporary record and the whole record copied when valid. Example integration layer outside the IR:

```iecst
TYPE TRecipe :
STRUCT
    Temp : INT;
    MixTime : DINT;
    Speed : INT;
END_STRUCT
END_TYPE

VAR_GLOBAL RETAIN
    Recipes : ARRAY[1..3] OF TRecipe;
END_VAR
```

The effect of the `RETAIN` attribute, initialization and power-loss retention depend on the selected runtime/target. The source IR remains `cold_nonretentive` and represents the three records using discrete variables to ensure export to different platforms.

## Veichi VC

The VC manual provides guidance for `BMOV` block data transfer (`doc_id=8d9225e42bea`, p. 105). When implemented on VC, the data transfer layer must validate the index and all parameters before copying the record into the retained area. **No source in the library** confirms the exact latch/retentive area and battery/flash policy of the VC model in use, verify this against that device's documentation.
