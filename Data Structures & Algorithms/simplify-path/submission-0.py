class Solution:
    def simplifyPath(self, path: str) -> str:
        file_folders = []

        i = 0
        # assuming we never get nonsense
        # this is lowkey a parser
        while i<len(path):
            if path[i]=='/':
                if i+2<len(path) and path[i+1]=='.' and path[i+2]=='.' and (i+3==len(path) or path[i+3]=='/'):
                    if i+3==len(path) or path[i+3]!='.': #/..
                        if file_folders:
                            file_folders.pop()
                        i+=3
                    else: #/....
                        i+=1
                        path_name = ''
                        while i<len(path) and path[i]!='/':
                            path_name+=path[i]
                            i+=1
                        file_folders.append(path_name)

                elif i+1<len(path) and path[i+1]=='.' and (i+2==len(path) or path[i+2]=='/'): #/. no-op
                    i+=2
                    continue
                elif i+1<len(path) and path[i+1]=='/': # /////
                    while i+1<len(path) and path[i+1]=='/':
                        i+=1
                else: # actual characters or '/' standalone
                    if i+1==len(path):
                        break
                    path_name = ''
                    i+=1
                    while i<len(path) and path[i]!='/':
                        path_name+=path[i]
                        i+=1
                    file_folders.append(path_name)
        if len(file_folders)==0: return '/'
        res = '/'.join(file_folders)
        res = '/'+res
        return res


                    
        