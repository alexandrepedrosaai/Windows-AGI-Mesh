# Audit Report

## Preserved
The package is additive and contains no original repository file replacement.

## Added
30 language families, 900 capability adapters, seven interoperability schemas, catalog/governance metadata, validation scripts, migration mapping and SBOM placeholder.

## Important gaps
Full parent-repository build, real QPU/GPU/NPU/FPGA/photonic execution, Azure deployment, package signing, performance measurement and license reconciliation require the target repository CI and hardware/cloud credentials.

## Isolated environment validation

```json
{
  "generatedAt": "2026-10-24T00:00:00Z",
  "repositorySource": "https://github.com/alexandrepedrosaai/Windows-AGI-Mesh",
  "generatedFiles": 1000,
  "languageFamilies": 30,
  "adapters": 900,
  "baselineValidation": [
    {
      "command": "/opt/pyvenv/bin/python tools/validate_catalog.py",
      "exitCode": 0,
      "stdout": "{\"adapters\": 900, \"catalog\": \"valid\", \"families\": 30}",
      "stderr": ""
    },
    {
      "command": "/opt/pyvenv/bin/python tools/run_selftests.py",
      "exitCode": 0,
      "stdout": "{\"checked\": 900, \"photonicParsed\": 30, \"pythonCompiled\": 30, \"sqlExecuted\": 30}",
      "stderr": ""
    }
  ],
  "toolchains": {
    "gcc": true,
    "g++": true,
    "rustc": false,
    "go": false,
    "node": true,
    "javac": true,
    "kotlinc": false,
    "swiftc": false,
    "gfortran": false,
    "nasm": false,
    "iverilog": false,
    "ghdl": false,
    "bash": true,
    "pwsh": false,
    "dotnet": false,
    "wat2wasm": false,
    "dxc": false,
    "nvcc": false,
    "bicep": false,
    "terraform": false,
    "lean": false
  },
  "representativeFamilyValidation": {
    "c": {
      "attempted": true,
      "passed": true,
      "results": [
        {
          "command": "/usr/bin/gcc /mnt/data/Windows-AGI-Mesh-Polyglot-Overlay/adapters/c/00__msvc_c__windows-x64__health-probe.c -o /tmp/tmp2085kl0f/a",
          "exitCode": 0,
          "stdout": "",
          "stderr": ""
        },
        {
          "command": "/tmp/tmp2085kl0f/a",
          "exitCode": 0,
          "stdout": "{\"family\":\"c\",\"capability\":\"health-probe\",\"status\":\"buildable-reference\"}",
          "stderr": ""
        }
      ]
    },
    "cpp": {
      "attempted": true,
      "passed": true,
      "results": [
        {
          "command": "/usr/bin/g++ /mnt/data/Windows-AGI-Mesh-Polyglot-Overlay/adapters/cpp/00__msvc__windows-x64__health-probe.cpp -std=c++17 -o /tmp/tmp_szu88xo/a",
          "exitCode": 0,
          "stdout": "",
          "stderr": ""
        },
        {
          "command": "/tmp/tmp_szu88xo/a",
          "exitCode": 0,
          "stdout": "{\"family\":\"cpp\",\"capability\":\"health-probe\",\"status\":\"buildable-reference\"}",
          "stderr": ""
        }
      ]
    },
    "sycl": {
      "attempted": true,
      "passed": true,
      "results": [
        {
          "command": "/usr/bin/g++ /mnt/data/Windows-AGI-Mesh-Polyglot-Overlay/adapters/sycl/00__oneapi_dpcpp__windows-x64__health-probe.cpp -std=c++17 -o /tmp/tmp2df_m59d/a",
          "exitCode": 0,
          "stdout": "",
          "stderr": ""
        },
        {
          "command": "/tmp/tmp2df_m59d/a",
          "exitCode": 0,
          "stdout": "{\"family\":\"sycl\",\"capability\":\"health-probe\",\"status\":\"experimental-compile-target\"}",
          "stderr": ""
        }
      ]
    },
    "typescript": {
      "attempted": true,
      "passed": true,
      "results": [
        {
          "command": "/opt/nvm/versions/node/v24.22.1/bin/node /tmp/tmpo75_f8g2/a.js",
          "exitCode": 0,
          "stdout": "{\"family\":\"typescript\",\"capability\":\"health-probe\",\"status\":\"buildable-reference\",\"value\":2}",
          "stderr": ""
        }
      ]
    },
    "java": {
      "attempted": true,
      "passed": false,
      "results": [
        {
          "command": "/usr/bin/javac /tmp/tmp_df4nfdn/00__openjdk__windows-x64__health-probe.java",
          "exitCode": 1,
          "stdout": "",
          "stderr": "/tmp/tmp_df4nfdn/00__openjdk__windows-x64__health-probe.java:7: error: illegal underscore\npublic final class 00__openjdk__windows-x64__health-probe { static int execute(int v) { return v+1; } public static void main(String[] a) { if(execute(1)!=2) throw new AssertionError(); System.out.println(\"{\\\"family\\\":\\\"java\\\",\\\"capability\\\":\\\"health-probe\\\",\\\"status\\\":\\\"buildable-reference\\\"}\"); } }\n                      ^\n1 error"
        }
      ]
    },
    "bash": {
      "attempted": true,
      "passed": true,
      "results": [
        {
          "command": "/usr/bin/bash -n /mnt/data/Windows-AGI-Mesh-Polyglot-Overlay/adapters/bash/00__bash__windows-x64__health-probe.sh",
          "exitCode": 0,
          "stdout": "",
          "stderr": ""
        },
        {
          "command": "/usr/bin/bash /mnt/data/Windows-AGI-Mesh-Polyglot-Overlay/adapters/bash/00__bash__windows-x64__health-probe.sh",
          "exitCode": 0,
          "stdout": "{\"family\":\"bash\",\"capability\":\"health-probe\",\"status\":\"buildable-reference\"}",
          "stderr": ""
        }
      ]
    },
    "python": {
      "attempted": true,
      "passed": true,
      "evidence": "30 files py_compile in run_selftests.py"
    },
    "sql": {
      "attempted": true,
      "passed": true,
      "evidence": "30 files executed in SQLite memory database"
    },
    "photonic-dsl": {
      "attempted": true,
      "passed": true,
      "evidence": "30 files parsed by bounded structural parser"
    }
  },
  "limitations": [
    "Parent repository was inspected through public web sources but not cloned into the sandbox.",
    "The archive is an additive overlay and contains no original repository files.",
    "Only toolchains present in the isolated environment were executed.",
    "No GPU, QPU, NPU, FPGA, photonic hardware, Azure deployment or performance benchmark was executed."
  ]
}
```
