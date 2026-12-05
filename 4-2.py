def p4(filename):

    count = 0
    
    with open(filename, "r", encoding="utf-8") as file:
        total_str = ""
        for line in file:
            curr_str = line.strip()
            total_str += curr_str
        for i in range(len(total_str)):
            pattern = list(total_str[:i+1])
            valid = True
            for s in range(0,len(total_str),i+1):
                curr_snip = list(total_str[s:s+i+1])
                for idx, c in enumerate(curr_snip):
                    if pattern[idx] == "?":
                        pattern[idx] = c
                    
                    if c != pattern[idx] and c != "?":
                        valid = False
            if valid:
                count += len(pattern)
                break                        
    return count

print(p4("inputs/4.txt"))