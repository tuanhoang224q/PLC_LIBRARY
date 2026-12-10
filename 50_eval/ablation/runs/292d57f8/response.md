## 1\. Instruction identification

| Field | Value |
| --- | --- |
| Instruction ID | fx5\_dmov |
| Mnemonic | DMOV |
| Vendor | Mitsubishi |
| PLC family | iQ-F/FX5 |
| Category | data\_transfer |
| Function | Transfer 32-bit binary data from source (s) to destination (d) |
| Verification | source\_checked |

Source document 31932c6bc71b, pp. 405–406.

## 2\. Complete block signature

**LD / FBD**

```
       DMOV
EN ────────── ENO
s  ────────── d
```

**Structured Text**

```
ENO := DMOV(EN, s, d);
```

The manual also documents the pulse-triggered variant.

```
ENO := DMOVP(EN, s, d);
```

## 3\. Operand definitions

| Operand | Direction | Data type | Description |
| --- | --- | --- | --- |
| EN | IN | BOOL | Execution condition |
| s | IN | ANY32 | Transfer source data or source device |
| d | OUT | ANY32 | Transfer destination device |
| ENO | OUT | BOOL | Execution result |

Source (s) supports the signed 32-bit binary range.

```
-2147483648 to +2147483647
```

Source 31932c6bc71b, p. 405.

## 4\. Supported CPU models

The Mitsubishi manual explicitly lists four models.

- FX5S
- FX5UJ
- FX5U
- FX5UC

Source 31932c6bc71b, p. 405.

## 5\. Applicable device classes

The manual's device table identifies these categories.

| Device class | Device symbols |
| --- | --- |
| Bit | X, Y, M, L, SM, F, B, SB, S |
| Word | T, ST, C, D, W, SD, SW, R |
| Double word | U\\G, Z, LC, LZ |
| Constant | K, H, E, $ |
| Other | Indirect specification |

**Evidence limitation**

The applicability indicators for individual operands (s) and (d) are corrupted in the processed text. Therefore, the complete supported-device combinations cannot be reliably established from this extraction.

The following device areas are explicitly confirmed by the instruction examples.

| Address | Device area | Usage |
| --- | --- | --- |
| X0 | Bit device X | Execution condition |
| D10 | Data register D | Source |
| D30 | Data register D | Destination |
| LC0 | Long counter LC | 32-bit source value |
| D21, D20 | Data registers D | Destination storage |

Source 31932c6bc71b, pp. 405–406.

## 6\. 32-bit storage constraints

DMOV transfers 32-bit binary data.

- Each source operand requires two words.
- Each destination operand requires two words.
- The source and destination must have sufficient consecutive storage.
- For D-register examples, D10 and D11 form the source storage area. D30 and D31 form the destination storage area.

The manual illustrates the 32-bit transfer using (s)+1, (s), (d)+1 and (d).

It also explicitly recommends DMOV when transferring a 32-bit arithmetic result, a 32-bit numeric value or a 32-bit device.

Source 31932c6bc71b, pp. 405–406.

## 7\. Original manual examples

**Example 1 — LD**

```
X0 ───── DMOV D10 D30
```

- X0 provides the execution condition.
- D10 is the source.
- D30 is the destination.

**Example 2 — 32-bit counter transfer**

```
Current value of LC0 → (D21, D20)
```

This example transfers the current value of long counter LC0 into the D-register pair D21 and D20.

Source 31932c6bc71b, pp. 405–406.

* * *

## 8\. Retrieval and verification status

| Operation | Result |
| --- | --- |
| list\_sources | Failed with KeyError: 'groups' in template aggregation |
| get\_instruction | Successful |
| search\_manual | Unavailable because 60\_index/library.db is missing |
| Processed source text | Successfully inspected |
| Source verification | source\_checked |
| GX Works3 compilation | Not performed |
| Hardware testing | Not performed |

Claude must restore FTS indexing using the appropriate session ID.

```
python tools/index_library.py --session Sxx --rebuild
```

The answer above uses the successful get\_instruction result and the original processed manual text as fallback evidence.

### Source

**doc\_id = 31932c6bc71b**

*MELSEC iQ-F FX5 Programming Manual (Instructions, Standard Functions/Function Blocks)*

- PDF p. 405 — Instruction signature, operands, CPU models and device table.
- PDF p. 406 — Program example and 32-bit transfer explanation.

**Conclusion:** The retrieved instruction is fx5\_dmov / DMOV for Mitsubishi iQ-F/FX5. CPU compatibility and operand signatures are established. The complete per-operand device applicability table remains partially unverified because its extracted indicators are corrupted.