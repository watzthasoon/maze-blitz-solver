import os
import shutil
import subprocess
import tempfile
import time

def main():
    input_dir = 'tests/input'
    ref_dir = 'tests/ref'
    
    input_files = sorted([f for f in os.listdir(input_dir) if f.endswith('.in')])
    passed = 0
    total = len(input_files)
    
    for filename in input_files:
        name = filename[:-3]
        in_path = os.path.join(input_dir, filename)
        ref_path = os.path.join(ref_dir, f"{name}.out")
        
        with tempfile.TemporaryDirectory() as temp_dir:
            shutil.copy(in_path, os.path.join(temp_dir, filename))
            out_sub_dir = os.path.join(temp_dir, 'out')
            
            start_time = time.time()
            result = subprocess.run(
                ['python3', 'main.py', temp_dir, out_sub_dir],
                capture_output=True,
                text=True
            )
            elapsed = time.time() - start_time
            
            prod_path = os.path.join(out_sub_dir, f"{name}.out")
            
            def get_norm_lines(p):
                if not os.path.exists(p):
                    return []
                with open(p, 'r', encoding='utf-8') as f:
                    return [line.rstrip() for line in f]
            
            prod_lines = get_norm_lines(prod_path)
            ref_lines = get_norm_lines(ref_path)
            
            is_pass = (result.returncode == 0 and prod_lines == ref_lines)
            if is_pass:
                passed += 1
                status = "PASS"
            else:
                status = "FAIL"
                
            print(f"{name}: {status} ({elapsed:.6f}s)")
            
    print(f"{passed}/{total} passed")

if __name__ == '__main__':
    main()
