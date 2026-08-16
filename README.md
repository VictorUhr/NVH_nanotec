# NVH Nanotec - Motor Control & Analysis System

A comprehensive Python and LabVIEW-based system for controlling Nanotec stepper and servo motors with integrated Noise, Vibration, and Harshness (NVH) analysis capabilities.

![Project Status](https://img.shields.io/badge/status-active-brightgreen)
![Python Version](https://img.shields.io/badge/python-3.7%20to%203.12-blue)
![License](https://img.shields.io/badge/license-Creative%20Commons%204.0-green)

---

## 🎯 Project Overview

This project provides a complete solution for:
- **Motor Control**: Direct control of Nanotec stepper and servo motors via CAN/Profinet protocols
- **Data Acquisition**: Real-time measurement and logging of motor parameters
- **NVH Analysis**: Noise, Vibration, and Harshness characterization of rotating machinery
- **LabVIEW Integration**: Professional measurement programs for automated testing

### Key Features
- CLI menu-driven interface for easy device interaction
- Hardware bus scanning and device discovery
- Firmware and bootloader updates
- Motor auto-tuning capabilities
- Real-time data sampling and callback mechanisms
- TDMS-based data storage and processing
- Profinet device support
- Object Dictionary (OD) interface for advanced configurations

---

## 📁 Project Structure

```
NVH_nanotec/
├── Python Scripts
│   ├── example.py                          # Main CLI application entry point
│   ├── 101-107_motor_run_script.py         # Motor automation scripts
│   ├── bus_functions_example.py            # CAN/Profinet bus operations
│   ├── device_functions_example.py         # Device management
│   ├── motor_functions_example.py          # Motor control functions
│   ├── sampler_example.py                  # Data sampling interface
│   ├── logging_functions_example.py        # Logging configuration
│   ├── od_interface_functions_example.py   # Object Dictionary access
│   ├── *_callback_example.py               # Event callback handlers
│   └── menu_*.py                           # Menu system utilities
│
├── LabVIEW Projects
│   ├── labview_nanotec.lvproj              # Main LabVIEW project
│   ├── Messprogramm-*.vi                   # Measurement programs
│   ├── Init_*.vi                           # Initialization VIs
│   ├── Start_*.vi                          # Control VIs
│   └── Stop_*.vi                           # Cleanup VIs
│
├── Data Processing
│   ├── data_processing/                    # Data analysis modules
│   ├── tdms/                               # TDMS file utilities
│   ├── Process_saved_TDMS.vi               # TDMS post-processing
│   └── Add_timeArray_inTDMS.vi            # TDMS utilities
│
└── Configuration
    ├── requirements.txt                    # Python dependencies
    ├── README_nanotec.md                   # Original setup guide
    └── LICENCE                             # License information
```

---

## 🚀 Quick Start

### Prerequisites

**Windows & Linux:**
- Python 3.7 to 3.12 (recommended: official distribution from [python.org](https://www.python.org/))
- Virtual environment (recommended)
- CAN/Profinet hardware adapter (optional for hardware testing)
- LabVIEW 2019 or later (for .vi files)

**Windows Only:**
- HMS Ixxat VCI 4 driver ([download](https://hmsnetworks.blob.core.windows.net/nlw/docs/default-source/products/ixxat/monitored/pc-interface-cards/vci-v4-0-1240-windows-11-10.zip))

**Optional:**
- PEAK PCAN driver ([download](https://www.peak-system.com/quick/DrvSetup))

### Installation

1. **Clone/Setup the project:**
   ```bash
   cd C:\Users\locos\PycharmProjects\NVH_nanotec
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv .env
   .\.env\Scripts\Activate.ps1    # Windows
   source .env/bin/activate        # Linux/macOS
   ```

3. **Install dependencies:**
   ```bash
   pip install wheel
   pip install -r requirements.txt
   ```

4. **Install Nanotec NanoLib wheel:**
   - Obtain the wheel file from your Nanotec package
   ```bash
   pip install path/to/nanotec_nanolib_win-X.X.X-py3-none-win_amd64.whl
   ```

5. **Verify installation:**
   ```bash
   python -c "import nanotec_nanolib; print('Success!')"
   ```

---

## 💻 Running the Application

### CLI Example Application

Start the interactive menu-driven application:
```bash
python example.py
```

**Menu Structure:**
1. **Hardware Bus Operations**: Scan, open, and close CAN/Profinet buses
2. **Device Management**: Discover and connect to Nanotec devices
3. **Device Control**: Read info, update firmware, manage programs
4. **Motor Operations**: Run, stop, auto-tune motors
5. **Data Sampling**: Record and analyze motor parameters
6. **Profinet**: Scan and manage Profinet devices

### Motor Automation Scripts

Run predefined motor control sequences:
```bash
python 101_motor_run_script.py   # Basic motor speed control
python 102_libaccessor.py        # Direct library access
python 103_simpleprofilevelo.py  # Simple velocity profile
```

---

## 📊 Working with Data

### TDMS Format
The project uses National Instruments TDMS (TDM Streaming) format for data storage:
- **Storage**: Real-time motor parameters and sensor data
- **Processing**: Use `Process_saved_TDMS.vi` for analysis
- **Visualization**: Load in LabVIEW or Python for post-processing

### Data Analysis Modules
```python
# Access data processing modules
from data_processing import *
```

---

## 🔧 Core Components

### Motor Control (Profile Velocity Mode)
```python
from device_functions_example import *
from nanotec_nanolib.Nanolib import OdIndex

# Set target velocity
nanolib_accessor.writeNumber(device, speed_rpm, OdIndex.odTargetVelocity, 32)
# Enable operation
nanolib_accessor.writeNumber(device, 0x0F, OdIndex.odControlWord, 16)
```

### Device Scanning & Connection
```bash
1. Scan hardware buses
2. Connect to hardware bus
3. Scan for devices
4. Connect to device
```

### Data Sampling
```bash
python sampler_example.py  # Real-time data acquisition
```

---

## 📚 File Organization Guide

| Pattern | Purpose |
|---------|---------|
| `*_functions_example.py` | NanoLib API wrapper functions |
| `*_callback_example.py` | Event handlers (scan, logging, data) |
| `menu_*.py` | CLI menu system components |
| `Messprogramm-*.vi` | Automated measurement programs |
| `Init_*.vi` | System initialization routines |
| `Read_*.vi` | Data acquisition routines |
| `Process_*.vi` | Data post-processing |
| `101-107_motor_run_script.py` | Motor automation examples |

---

## 🔗 Dependencies

- **nanotec_nanolib**: Nanotec device communication library
- **wheel**: Package management
- **Python stdlib**: time, signal, sys, threading

See `requirements.txt` for complete list.

---

## 🛠️ Troubleshooting

### CAN Hardware Issues
- Ensure drivers are installed (HMS Ixxat VCI 4 or PEAK)
- Check device connections and power
- Verify CAN protocol in NanoLib settings

### Connection Failures
- Run bus hardware scan first
- Ensure devices are powered and connected
- Check firmware version compatibility
- Review device logs

### Data Not Recording
- Verify TDMS file paths are accessible
- Check disk space availability
- Enable data sampling callbacks before acquisition

---

## 📖 Additional Resources

- [Nanotec Official Website](https://www.nanotec.de/)
- [NanoLib Documentation](https://www.nanotec.de/en/service/support/software/nanolib)
- [Creative Commons License CC-BY 4.0](https://creativecommons.org/licenses/by/4.0/)

---

## 📝 License

This project includes:
- **Source Code**: Creative Commons Attribution 4.0 International (CC-BY-4.0)
- **Binary Components**: Creative Commons Attribution-NoDerivatives 4.0 (CC-BY-ND-4.0)

See LICENSE file for complete details.

---

## 👤 Authors

- Nanotec GmbH & Co. KG - NanoLib Framework
- Michael Milbradt - Example Application (v1.0+)
- Project Maintainers

---

## 🐛 Known Limitations

- Python 3.7 to 3.12 only (3.13+ not yet supported)
- CAN hardware drivers may have platform-specific issues
- TDMS processing requires significant disk space for large datasets
- LabVIEW components require LabVIEW 2019 or newer

---

**Last Updated**: 2026-08-16  
**Project Status**: Active Development

