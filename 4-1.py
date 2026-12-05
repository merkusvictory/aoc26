def p4(filename):

    count = 0
    
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            curr_str = line.strip()
            for i in range(len(curr_str)):
                pattern = list(curr_str[:i+1])
                valid = True
                for s in range(0,len(curr_str),i+1):
                    curr_snip = list(curr_str[s:s+i+1])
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