import allpairspy
import subprocess
import json
from datetime import datetime
import os

# Define the four configuration parameters for cppcheck
# Based on cppcheck documentation:
# 1. --enable: different check severities
# 2. --std: C++ standard versions
# 3. --platform: platform-specific types and sizes
# 4. Additional flag: --check-level (exhaustive vs normal)

configurations = [
    # --enable options (different check severities)
    ["warning", "performance", "portability", "style", "all"],
    
    # --std options (C++ standards)
    ["c++03", "c++11", "c++14", "c++17", "c++20"],
    
    # --platform options (platform types)
    ["unix32", "unix64", "win32A", "win64"],
    
    # --check-level options (thoroughness)
    ["normal", "exhaustive"]
]

# Generate all-pairs test cases
print("=" * 80)
print("GENERATING TEST CASES USING ALLPAIRSPY")
print("=" * 80)
print(f"\nConfiguration Parameters:")
print(f"1. --enable: {configurations[0]}")
print(f"2. --std: {configurations[1]}")
print(f"3. --platform: {configurations[2]}")
print(f"4. --check-level: {configurations[3]}")
print()

# Generate pairwise combinations
test_cases = []
for i, pairs in enumerate(allpairspy.AllPairs(configurations)):
    test_case = {
        "id": i + 1,
        "enable": pairs[0],
        "std": pairs[1],
        "platform": pairs[2],
        "check_level": pairs[3]
    }
    test_cases.append(test_case)
    print(f"Test Case {test_case['id']:2d}: "
          f"--enable={test_case['enable']:12s} "
          f"--std={test_case['std']:7s} "
          f"--platform={test_case['platform']:7s} "
          f"--check-level={test_case['check_level']}")

print(f"\nTotal test cases generated: {len(test_cases)}")
print("=" * 80)

# Target directory to scan
target_dir = "HPC-Compiler-Fuzzers"

# Create results directory
results_dir = "test_results"
os.makedirs(results_dir, exist_ok=True)

# Execute each test case
print("\n" + "=" * 80)
print("EXECUTING TEST CASES WITH CPPCHECK")
print("=" * 80)

execution_results = []

for test_case in test_cases:
    print(f"\n[Test Case {test_case['id']}]")
    print(f"Command: cppcheck --enable={test_case['enable']} "
          f"--std={test_case['std']} --platform={test_case['platform']} "
          f"--check-level={test_case['check_level']} {target_dir}")
    
    # Build the cppcheck command
    cmd = [
        "cppcheck",
        f"--enable={test_case['enable']}",
        f"--std={test_case['std']}",
        f"--platform={test_case['platform']}",
        f"--check-level={test_case['check_level']}",
        "--quiet",  # Reduce verbosity
        target_dir
    ]
    
    # Execute the command
    start_time = datetime.now()
    try:
        result = subprocess.run(
            cmd,
            cwd=os.path.dirname(os.path.abspath(__file__)),
            capture_output=True,
            text=True,
            timeout=300  # 5 minute timeout
        )
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        
        # Store execution result
        execution_result = {
            "test_case_id": test_case['id'],
            "config": test_case,
            "command": " ".join(cmd),
            "return_code": result.returncode,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "duration_seconds": duration,
            "timestamp": start_time.isoformat()
        }
        execution_results.append(execution_result)
        
        print(f"Status: {'SUCCESS' if result.returncode == 0 else 'FAILED'}")
        print(f"Duration: {duration:.2f}s")
        print(f"Return Code: {result.returncode}")
        
        if result.stdout:
            print(f"Output: {result.stdout[:200]}...")
        if result.stderr:
            print(f"Errors/Warnings: {result.stderr[:200]}...")
        
        # Save individual result to file
        result_file = os.path.join(results_dir, f"test_case_{test_case['id']:02d}.txt")
        with open(result_file, 'w') as f:
            f.write(f"Test Case {test_case['id']}\n")
            f.write("=" * 80 + "\n")
            f.write(f"Configuration:\n")
            f.write(f"  --enable={test_case['enable']}\n")
            f.write(f"  --std={test_case['std']}\n")
            f.write(f"  --platform={test_case['platform']}\n")
            f.write(f"  --check-level={test_case['check_level']}\n")
            f.write(f"\nCommand: {' '.join(cmd)}\n")
            f.write(f"Return Code: {result.returncode}\n")
            f.write(f"Duration: {duration:.2f}s\n")
            f.write(f"Timestamp: {start_time.isoformat()}\n")
            f.write("\n" + "=" * 80 + "\n")
            f.write("STDOUT:\n")
            f.write(result.stdout)
            f.write("\n" + "=" * 80 + "\n")
            f.write("STDERR:\n")
            f.write(result.stderr)
        
    except subprocess.TimeoutExpired:
        print(f"Status: TIMEOUT (exceeded 300s)")
        execution_result = {
            "test_case_id": test_case['id'],
            "config": test_case,
            "command": " ".join(cmd),
            "status": "TIMEOUT",
            "timestamp": start_time.isoformat()
        }
        execution_results.append(execution_result)
    except Exception as e:
        print(f"Status: ERROR - {str(e)}")
        execution_result = {
            "test_case_id": test_case['id'],
            "config": test_case,
            "command": " ".join(cmd),
            "status": "ERROR",
            "error": str(e),
            "timestamp": start_time.isoformat()
        }
        execution_results.append(execution_result)

# Save summary results to JSON
summary_file = os.path.join(results_dir, "summary.json")
with open(summary_file, 'w') as f:
    json.dump({
        "total_test_cases": len(test_cases),
        "test_cases": test_cases,
        "execution_results": execution_results,
        "generated_at": datetime.now().isoformat()
    }, f, indent=2)

print("\n" + "=" * 80)
print("EXECUTION SUMMARY")
print("=" * 80)
print(f"Total test cases: {len(test_cases)}")
success_count = sum(1 for r in execution_results if r.get('return_code') == 0)
print(f"Successful: {success_count}")
print(f"Failed: {len(execution_results) - success_count}")
print(f"\nResults saved to: {results_dir}/")
print(f"Summary JSON: {summary_file}")
print("=" * 80)
