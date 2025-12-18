# AES vs RC4 Cryptographic Benchmark

## Overview
This Python script performs a comprehensive comparative analysis between AES-128 and RC4 encryption algorithms, measuring their performance in terms of **speed** and **memory usage** across different file sizes.

## Features
✅ Automated test file generation (100KB, 1MB, 5MB, 10MB)
✅ AES-128 encryption (ECB mode with PKCS7 padding)
✅ RC4 (ARC4) stream cipher encryption
✅ Precise time measurement using `time` module
✅ Peak memory tracking using `tracemalloc`
✅ Results exported to CSV file
✅ Automated visualization with side-by-side bar charts
✅ Clean tabular output using Pandas DataFrame

## Installation

### Step 1: Install Required Dependencies
```bash
pip install pycryptodome pandas matplotlib
```

Or use the requirements file:
```bash
pip install -r requirements.txt
```

### Step 2: Run the Script
```bash
python crypto_benchmark.py
```

## Output Files
After execution, the script generates:

1. **crypto_benchmark_results.csv** - Detailed benchmark data
2. **crypto_benchmark_chart.png** - Visual comparison chart
3. **benchmark_data/** - Directory containing test files

## Sample Output

```
============================================================
CRYPTOGRAPHIC ALGORITHM BENCHMARK: AES vs RC4
============================================================

STEP 1: Generating Test Files
============================================================
Creating 100KB test file...
✓ Created: benchmark_data\test_100KB.txt (100KB)
...

STEP 2: Running Encryption Benchmarks
============================================================
Benchmarking with 100KB file...
  → Testing AES-128 (ECB mode)...
     Time: 0.002500s | Memory: 0.2100 MB
  → Testing RC4...
     Time: 0.001200s | Memory: 0.1800 MB
...

📊 BENCHMARK RESULTS:
 Algorithm File Size  Time (seconds)  Memory (MB)
  AES-128      100KB        0.002500       0.2100
      RC4      100KB        0.001200       0.1800
  AES-128        1MB        0.015000       1.5000
      RC4        1MB        0.008000       1.2000
...
```

## Technical Details

### Algorithms Implemented
- **AES-128**: Block cipher, ECB mode, PKCS7 padding, 128-bit key
- **RC4**: Stream cipher, variable key length (using 128-bit for comparison)

### Metrics Measured
- **Encryption Time**: Total time to encrypt data (seconds)
- **Peak Memory**: Maximum memory consumed during encryption (MB)

### Libraries Used
- `pycryptodome`: Cryptographic implementations
- `tracemalloc`: Memory profiling
- `pandas`: Data manipulation and CSV export
- `matplotlib`: Chart generation
- `time`: Performance timing

## Requirements
- Python 3.7+
- Windows/Linux/macOS

## Notes
- AES uses ECB mode for simplicity (not recommended for production)
- Test files are randomly generated text data
- Memory measurements include Python overhead

## Author
Cryptography Research Project - December 2025
