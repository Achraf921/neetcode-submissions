class Solution:
    def addBinary(self, a: str, b: str) -> str:
        carry = '0'
        res = [] # since strings are immutable, we'll also add in the reverse order
        # 11, 11, 10
        for i in range(-1, -min(len(a),len(b))-1,-1):
            if a[i]=='1' and b[i]=='1':
                if carry=='1': res.append('1')
                else:
                    res.append('0')
                    carry='1'
            elif a[i]=='1' or b[i]=='1':
                if carry=='1':
                    res.append('0')
                else:
                    res.append('1')
            else: # all zeros
                if carry=='1': 
                    res.append('1')
                    carry='0'
                else: res.append('0')
        # now that we have cleared both, i being still in scope
        if len(a)>len(b):
            for i in range (-len(b)-1,-len(a)-1,-1):
                if a[i]=='1':
                    if carry=='1':
                        res.append('0')
                    else:
                        res.append('1')
                elif a[i]=='0':
                    if carry=='1': 
                        res.append('1')
                        carry='0'
                    else: res.append('0')
        elif len(a)<len(b):
            for i in range (-len(a)-1,-len(b)-1,-1):
                if b[i]=='1':
                    if carry=='1':
                        res.append('0')
                    else:
                        res.append('1')
                elif b[i]=='0':
                    if carry=='1': 
                        res.append('1')
                        carry='0'
                    else: res.append('0')
        if carry=='1':
            res.append('1')
        return ''.join(list(reversed(res)))
        