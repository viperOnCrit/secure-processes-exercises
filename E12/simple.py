import json
import os

def multiply(v1, v2):
    return v1 * v2 

def simpleFuzzer(): 
    script_dir = os.path.dirname(os.path.abspath(__file__))
    blns_path = os.path.join(script_dir, 'blns.json')
    
    with open(blns_path, 'r', encoding='utf-8') as f:
        naughty_strings = json.load(f)
    
    print(f"Loaded {len(naughty_strings)} test strings from blns.json")
    print("=" * 60)
    
    error_records = []
    tests_run = 0
    max_errors = 10
    
    for i, test_string in enumerate(naughty_strings):
        for j, test_string2 in enumerate(naughty_strings):
            tests_run += 1
            try:
                result = multiply(test_string, test_string2)
                    
            except Exception as e:
                error_record = {
                    'test_num': tests_run,
                    'input1': test_string,
                    'input2': test_string2,
                    'exception_type': type(e).__name__,
                    'exception_message': str(e)
                }
                error_records.append(error_record)
                print(f"Error #{len(error_records)} found at test {tests_run}")
                
                if len(error_records) >= max_errors:
                    print(f"\nCollected {max_errors} errors. Stopping fuzzer.")
                    break
        
        if len(error_records) >= max_errors:
            break
    
    print("\n" + "=" * 60)
    print(f"Fuzzing complete!")
    print(f"Total tests run: {tests_run}")
    print(f"Total errors recorded: {len(error_records)}")
    print("=" * 60)
    
    if error_records:
        print("\nRecorded Errors:\n")
        for idx, error in enumerate(error_records, 1):
            print(f"Error #{idx} (Test #{error['test_num']}):")
            print(f"  Exception: {error['exception_type']}: {error['exception_message']}")
            print(f"  Input 1: {repr(error['input1'])}")
            print(f"  Input 2: {repr(error['input2'])}")
            print("-" * 60)
        
        # Save to file
        output_file = os.path.join(script_dir, 'error_messages.txt')
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("Fuzzing Error Report\n")
            f.write("=" * 60 + "\n\n")
            for idx, error in enumerate(error_records, 1):
                f.write(f"Error #{idx} (Test #{error['test_num']}):\n")
                f.write(f"  Exception: {error['exception_type']}: {error['exception_message']}\n")
                f.write(f"  Input 1: {repr(error['input1'])}\n")
                f.write(f"  Input 2: {repr(error['input2'])}\n")
                f.write("-" * 60 + "\n")
        
        print(f"\nError messages saved to: {output_file}")


if __name__=='__main__':
    simpleFuzzer()
