# FB_OF_PLC - Function Block Collection for PLC/CODESYS

This repository contains a collection of CODESYS programs, function blocks, and libraries for Programmable Logic Controllers (PLCs).

## Repository Structure

```
FB_OF_PLC/
├── examples/           # Sample CODESYS projects
├── libraries/          # Compiled CODESYS libraries
├── documentation/      # Documentation and application notes
└── tutorials/          # Learning resources and tutorials
```

## Contents

### Examples (`/examples`)

Sample CODESYS projects demonstrating various PLC programming concepts:

- **1_EtherCAT_Sample_single_axis.project** - EtherCAT single-axis motion control example
- **4_EtherCAT_Sample_single_axis.project** - Additional EtherCAT motion control sample
- **AMP_Modbus_TCP_Sample.project** - Modbus TCP communication sample with Applied Motion EtherNet/IP devices

### Libraries (`/libraries`)

Pre-compiled CODESYS function block libraries:

- **2_AMP_EthernetIP_Library_ST_rev1.compiled-library** - EtherNet/IP library for Applied Motion Products (Structured Text)
- **AMP_M5_MDX+_Library_RevA.compiled-library** - Motion control library for MDX+ and M5 servo drives

### Documentation (`/documentation`)

Technical documentation and application notes:

- **3_APPN0061_RevA1_Ethernet IP Function Blocks for Codesys.zip** - Application note with detailed EtherNet/IP function block documentation
- **AppliedMotion_README.md** - Applied Motion Products CODESYS resources guide
- **WAGO_README.md** - WAGO PLC programming resources guide

### Tutorials (`/tutorials`)

Learning materials for CODESYS programming:

- **Codesys for Beginners Part 1** - Introduction to CODESYS programming
- **Codesys for Beginners Part 2** - Advanced CODESYS concepts

## Technologies

- **CODESYS** - Industrial automation software platform (IEC 61131-3 standard)
- **Structured Text (ST)** - High-level programming language for PLCs
- **EtherCAT** - Industrial Ethernet fieldbus protocol
- **EtherNet/IP** - Industrial protocol for automation
- **Modbus TCP** - Communication protocol for industrial devices

## Key Features

- Industrial motion control examples
- Servo drive integration (MDX+, M5 drives)
- Industrial communication protocols (EtherCAT, EtherNet/IP, Modbus TCP)
- Pre-compiled function block libraries
- Structured Text programming examples
- Beginner-friendly tutorials

## Usage

1. Open CODESYS development environment
2. Import the desired project file from `/examples` or library from `/libraries`
3. Configure your PLC hardware settings
4. Build and download to your target PLC device
5. Refer to `/documentation` for detailed usage instructions

## Requirements

- CODESYS Development System (V3.x or compatible)
- Compatible PLC hardware (WAGO, Applied Motion Products, or other CODESYS-supported controllers)
- Appropriate communication interfaces (EtherCAT, EtherNet/IP, or Modbus TCP)

## Resources

This repository aggregates content from the following open-source projects:

- [Applied Motion Products CODESYS](https://github.com/AppliedMotionProducts/CODESYS) - Sample programs and function block libraries
- [WAGO PLC Tutorials](https://github.com/ADeepTech/WAGO-PLC-Tutorials) - Comprehensive CODESYS and e!COCKPIT tutorials

## Contributing

Contributions are welcome! Please feel free to submit pull requests with additional:
- Function blocks
- Sample projects
- Documentation improvements
- Tutorial content

## License

Please refer to the individual source repositories for specific license information:
- Applied Motion Products content: See AppliedMotion_README.md
- WAGO Tutorials content: See WAGO_README.md

## Getting Started

If you're new to CODESYS:
1. Start with the tutorials in `/tutorials/Codesys for Beginners Part 1`
2. Explore the sample projects in `/examples`
3. Import and test the libraries in `/libraries`
4. Review the documentation in `/documentation` for detailed implementation guides

## Support

For issues related to:
- Applied Motion Products libraries: Refer to their [GitHub repository](https://github.com/AppliedMotionProducts/CODESYS)
- WAGO PLC programming: Refer to [WAGO tutorials](https://github.com/ADeepTech/WAGO-PLC-Tutorials)

---

**Note**: This is a curated collection of CODESYS resources for educational and development purposes. Always test thoroughly before deploying to production systems.
