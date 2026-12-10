## 1\. Instruction identification

| Field | Value |
| --- | --- |
| Vendor | Mitsubishi |
| PLC family | iQ-F / FX5 |
| Instruction ID | fx5\_dmov |
| Mnemonic | DMOV |
| Category | data\_transfer |
| Description | Transfer 32-bit binary data from source (s) to destination (d) |
| Supported languages | LD, ST, FBD |
| Source document | 31932c6bc71b |
| PDF pages | 405–406 |

## 2\. Supported CPU models

The Mitsubishi programming manual explicitly lists four supported models.

- FX5S
- FX5UJ
- FX5U
- FX5UC

Source 31932c6bc71b, p. 405.

## 3\. Complete block signature

### FBD / LD

```
        EN
         |
    +----------+
s --|          |-- ENO
    |   DMOV   |
d --|          |
    +----------+
```

### Structured Text

```
ENO := DMOV(EN, s, d);
```

The manual also documents the pulse-triggered variant.

```
ENO := DMOVP(EN, s, d);
```

## 4\. Operand definitions

| Operand | Direction | Data type | Description |
| --- | --- | --- | --- |
| EN | Input | BOOL | Execution condition |
| s | Input | ANY32 | Source data or source device |
| d | Output | ANY32 | Destination device |
| ENO | Output | BOOL | Execution result |

The source operand supports signed 32-bit binary values.

Range:

```
-2147483648 to +2147483647
```

Source 31932c6bc71b, p. 405.

## 5\. Applicable device classes

The manual's applicability table identifies these device categories.

| Category | Device identifiers |
| --- | --- |
| Bit devices | X, Y, M, L, SM, F, B, SB, S |
| Word devices | T, ST, C, D, W, SD, SW, R |
| Double-word devices | U/G, Z, LC, LZ |
| Constants | K, H, E, $ |
| Indirect specification | Separate category in the manual |

Important limitation: the text extraction does not preserve the symbols indicating which device classes are permitted for each operand. Therefore, the complete source/destination applicability matrix remains unverified.

The manual explicitly demonstrates LC0 as a source and D devices as destinations.

Source 31932c6bc71b, pp. 405–406.

## 6\. 32-bit storage constraints

DMOV transfers 32 bits.

Each 32-bit operand requires two consecutive 16-bit words.

For example:

```
Source:
D10
D11

Destination:
D30
D31
```

The manual illustrates the transfer using (s), (s)+1, (d) and (d)+1.

Important considerations:

- Allocate two words for the source.
- Allocate two words for the destination.
- Verify that both word ranges are valid.
- Preserve the 32-bit data representation.

Source 31932c6bc71b, pp. 405–406.

## 7\. Examples from the repository

### Example 1 — Ladder

```
X0 ─────── DMOV D10 D30
```

Address mapping:

| Address | Device area | Function |
| --- | --- | --- |
| X0 | Input relay | Execution condition |
| D10 | Data register | Source |
| D30 | Data register | Destination |

Each D operand occupies two consecutive words.

### Example 2 — Structured Text

```
eno_result := DMOV(X0, D10, D30);
```

### Example 3 — Long counter

The Mitsubishi manual provides another example.

```
(Current value of LC0) → (D21, D20)
```

Address mapping:

| Address | Device area | Function |
| --- | --- | --- |
| LC0 | Long counter | 32-bit source |
| D21, D20 | Data registers | Destination |

Source 31932c6bc71b, p. 406.

* * *

## 8\. Source references

| Document ID | Document | PDF pages |
| --- | --- | --- |
| 31932c6bc71b | MELSEC iQ-F FX5 Programming Manual (Instructions, Standard Functions/Function Blocks) | 405–406 |

Repository records:

- 20\_structured/instructions/mitsubishi\_fx5/fx5\_dmov.json
- 20\_structured/instructions/S11\_MITSUBISHI\_FX5\_SHIFT\_COMPARE\_DATA.md
- 10\_processed/text/02\_MITSUBISHI/31932c6bc71b.md

**Verification status:** source\_checked.

The instruction has been checked against the Mitsubishi manual. Compilation in GX Works3 and execution on physical PLC hardware have not been verified.

**MCP note:** list\_sources returned KeyError: 'groups' while assembling its template information. The subsequent get\_instruction call successfully returned the exact FX5 DMOV record.