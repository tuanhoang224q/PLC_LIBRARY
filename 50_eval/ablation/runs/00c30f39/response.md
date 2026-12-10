## 1\. Instruction identification

| Field | Value |
| --- | --- |
| Instruction ID | fx5\_dmov |
| Mnemonic | DMOV |
| Vendor | Mitsubishi |
| PLC family | iQ-F / FX5 |
| Category | data\_transfer |
| Function | Transfer 32-bit binary data from source (s) to destination (d) |
| Supported languages | LD, ST, FBD |

The manual uses the heading DMOV(P), covering normal and pulse execution forms.

## 2\. Complete block signature

**FBD / LD**

```
        DMOV
EN  ------------ ENO
s   ------------ 
d   ------------ 
```

**Structured Text**

```
ENO := DMOV(EN, s, d);
```

Pulse execution variant:

```
ENO := DMOVP(EN, s, d);
```

## 3\. Operand definitions

| Operand | Direction | Data type | Description |
| --- | --- | --- | --- |
| EN | IN | BOOL | Execution condition |
| s | IN | ANY32 | Source data or source device |
| d | OUT | ANY32 | Destination device |
| ENO | OUT | BOOL | Execution result |

Additional constraints:

- s supports signed 32-bit binary values.
- Source range: \-2147483648 to +2147483647.
- Both source and destination require two consecutive 16-bit words.
- Destination retains its previous value when the instruction is not executed.

## 4\. Supported CPU models

The Mitsubishi manual explicitly lists four models.

| CPU model | Supported |
| --- | --- |
| FX5S | Yes |
| FX5UJ | Yes |
| FX5U | Yes |
| FX5UC | Yes |

## 5\. Applicable device classes

The manual's applicability matrix contains these device groups.

| Device class | Devices |
| --- | --- |
| Bit | X, Y, M, L, SM, F, B, SB, S |
| Word | T, ST, C, D, W, SD, SW, R |
| Double word / associated devices | U\\G, Z, LC, LZ |
| Constants | K, H, E, $ |

**Evidence limitation:** The applicability markers for individual operands are corrupted in the extracted text. Therefore, the complete per-operand applicability matrix cannot be reliably reconstructed.

The examples on the same manual pages explicitly demonstrate D-register and LC-device usage.

## 6\. Example addresses and storage

### Example 1 – LD

```
X0  ----[ DMOV D10 D30 ]
```

| Address | Device area | Function |
| --- | --- | --- |
| X0 | Input bit device | Execution condition |
| D10 | Data register | Source |
| D30 | Data register | Destination |

Because DMOV transfers 32-bit data:

- Source occupies D10 and D11.
- Destination occupies D30 and D31.

### Example 2 – Long counter

The manual provides this example:

```
(Current value of LC0) → (D21, D20)
```

| Address | Device area | Function |
| --- | --- | --- |
| LC0 | Long counter | 32-bit source value |
| D21, D20 | Data registers | 32-bit destination storage |

This demonstrates transferring a long-counter current value into two consecutive data registers.

## 7\. Source references

**Primary source**

- Document ID: 31932c6bc71b
- Document: MELSEC iQ-F FX5 Programming Manual (Instructions, Standard Functions/Function Blocks)
- PDF pages: **405–406**
- Manual printed pages: 403–404
- Manual number: JY997D55801-AC

Page 405 contains the instruction signature, CPU models, operand definitions and applicable-device matrix.

Page 406 contains the 32-bit transfer explanation and LC0 example.

## 8\. Verification limitations

- Repository record verification: source\_checked.
- get\_instruction successfully retrieved fx5\_dmov.
- map\_address reports that the repository currently has no FX5 memory map.
- list\_sources encountered KeyError: 'groups'.
- No GX Works3 compilation or physical PLC test has been performed.

**Conclusion:** The exact instruction is fx5\_dmov, mnemonic DMOV, for Mitsubishi iQ-F/FX5. Its four supported CPU models and 32-bit operand structure are confirmed by the Mitsubishi manual.