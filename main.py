import os
import sys

def solve():
    in_dir = sys.argv[1] if len(sys.argv) > 1 else '/input'
    out_dir = sys.argv[2] if len(sys.argv) > 2 else '/output'
    
    os.makedirs(out_dir, exist_ok=True)
    
    for filename in os.listdir(in_dir):
        if not filename.endswith('.in'):
            continue
        in_path = os.path.join(in_dir, filename)
        out_name = filename[:-3] + '.out'
        out_path = os.path.join(out_dir, out_name)
        
        data = open(in_path).read()
        rows = data.split(chr(10))
        cursor = 0
        
        while cursor < len(rows) and not rows[cursor]:
            cursor += 1
            
        if cursor >= len(rows):
            continue
            
        T = int(rows[cursor])
        cursor += 1
        
        results = []
        for _ in range(T):
            while cursor < len(rows) and not rows[cursor]:
                cursor += 1
            if cursor >= len(rows):
                break
            
            rc_line = rows[cursor].split()
            cursor += 1
            if not rc_line:
                continue
            R = int(rc_line[0])
            C = int(rc_line[1])
            
            padded_size = (R + 2) * (C + 2)
            padded = bytearray(b'#' * padded_size)
            
            row_len = C + 2
            for r in range(R):
                while cursor < len(rows) and rows[cursor] == '':
                    cursor += 1
                if cursor >= len(rows):
                    break
                row_str = rows[cursor]
                cursor += 1
                padded[(r + 1) * row_len + 1 : (r + 1) * row_len + 1 + C] = row_str.encode()
                
            spos = padded.find(83)
            epos = padded.find(69)
            
            if spos == epos:
                results.append('0')
                continue
                
            dist = [-1] * padded_size
            dist[spos] = 0
            queue = [spos]
            head = 0
            
            found = False
            while head < len(queue):
                curr = queue[head]
                head += 1
                
                if curr == epos:
                    found = True
                    break
                    
                d = dist[curr]
                d_next = d + 1
                
                for n in (curr - row_len, curr + row_len, curr - 1, curr + 1):
                    if dist[n] == -1 and padded[n] != 35:
                        dist[n] = d_next
                        if n == epos:
                            found = True
                            break
                        queue.append(n)
                if found:
                    break
                    
            if dist[epos] != -1:
                results.append(str(dist[epos]))
            else:
                results.append('-1')
                
        with open(out_path, 'w') as f:
            f.write('\n'.join(results) + '\n')

if __name__ == '__main__':
    solve()
