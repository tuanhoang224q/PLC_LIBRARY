## Mitsubishi iQ-F/FX5 — DMOV

### 1\. Instruction identification

| Field | Value |
| --- | --- |
| Instruction ID | fx5\_dmov |
| Mnemonic | DMOV |
| Vendor | Mitsubishi |
| Family | iQ-F/FX5 |
| Category | data\_transfer |
| Function | Transfer 32-bit binary data from source s to destination d |
| Languages | LD, ST, FBD |
| Verification | source\_checked |

Source 31932c6bc71b, pp. 405–406.

### 2\. Complete block signature

```
DMOV(
    EN  : BOOL,
    s   : ANY32,
    d   : ANY32
) : ENO BOOL
```

| Operand | Direction | Data type | Description |
| --- | --- | --- | --- |
| EN | IN | BOOL | Execution condition |
| s | IN | ANY32 | Source value or device area |
| d | OUT | ANY32 | Destination area |
| ENO | OUT | BOOL | Execution status |

Source 31932c6bc71b, pp. 405–406.

### 3\. Supported CPU models

The manual defines FX5 as including these CPU families.

- FX5S
- FX5UJ
- FX5U
- FX5UC

Specific CPU model suffixes are listed in the manual's terminology section.

Source 31932c6bc71b, pp. 405–406 and terminology section.

### 4\. Applicable device classes

The structured instruction record identifies both operands as ANY32.

The manual's general device classification includes the following classes.

| Device class | Examples |
| --- | --- |
| Bit devices | X, Y, M, L, SM, F, B, SB, S |
| Word devices | T, ST, C, D, W, SD, SW, R |
| Module devices | U□\\G□ |
| Index devices | Z, LZ |
| Constants | K, H |
| File registers | E |

Important: the general device table is not sufficient to establish that every listed device is valid for DMOV. The instruction-specific applicability table must be checked before selecting an operand.

Source 31932c6bc71b, pp. 405–406.

### 5\. 32-bit storage constraints

Each 32-bit operand occupies two consecutive 16-bit words.

For example:

- Source D10 uses D10 and D11.
- Destination D30 uses D30 and D31.

The destination therefore requires two consecutive words.

Source 31932c6bc71b, pp. 405–406.

### 6\. Example addresses

**Ladder**

```
X0 ───────── DMOV D10 D30
```

| Element | Address | Device area |
| --- | --- | --- |
| Execution condition | X0 | Input relay |
| Source | D10 | Data register |
| Destination | D30 | Data register |

**ST representation**

```
eno_result := DMOV(X0, D10, D30);
```

The ST representation is illustrative and requires appropriate declarations.

Source 31932c6bc71b, pp. 405–406.

### 7\. Verification status

| Verification level | Status |
| --- | --- |
| Source checked | Yes |
| Software checked | No |
| IDE compiled | No |
| Simulated | No |
| Hardware tested | No |

### Sources

- doc\_id=31932c6bc71b, pp. 405–406 — DMOV instruction reference.
- doc\_id=31932c6bc71b — CPU terminology and supported model definitions.

**Evidence limitation:** The exact DMOV-specific device applicability table and its detailed CPU compatibility conditions have not been independently extracted. Those details should be verified against the instruction's original PDF pages before being treated as confirmed.