class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        # assuming all same owners have the same name since nothing about
        # which name to pick is specified, we pretty much want to know 
        # if there is a path from one user to another through their email
        
        # bruteforce would come down to get a user and for all of it's emails, 
        # search all other users which would be O(m^2) 
        # perhaps all emails are sure to be unique and names aren't
        # perhaps indexes are unique, hence we could use indexes as vertices 
        # and emails as edges and find all SCCs through union find, using one index as 
        # leader and doing quick union w/ path compression and union by size
        
        # first I build the adj list using name, index tuples as those are guaranteed
        # to be unique 

        # perhaps, if we decide to treat both accounts and emails as atomic objects
        # and hence vertices here, we could find all unions and then create a big account
        # out of each unique component 
        # let's try to build an adjacency list, we kind of already have it in one way 
        # but perhaps let's try to do it in the other way to have all elements 
        adj = {} # we'll use a set for easy insertion and then iterate over it's
        # elements, perhaps we could already try to build the adj list from that too
        # I think we also may want to use a set to store the edges to easily check
        # and do our union later, perhaps this is starting to look more like we'll need a
        # BFS

        for i, lst in enumerate(accounts):
            name, email_list = lst[0], lst[1:]
            for email in email_list:
                if email in adj:
                    adj[email].add(i)
                else: 
                    adj[email] = {i}
            if i in adj:
                for email in email_list:
                    adj[i].add(email)
            else:
                adj[i] = set(email_list)
        
        # O(2S)

        # gmail -> neet -> outlook -> alice # I guess I just need to bfs and 
        # collect all indices and then merge

        # now we should be able to truly BFS, collecting the indices mainly as it would
        # make it easier to later merge, we also want to, but we need to run multiple
        # BFSs, removing the visited elements each time, perhaps should we just we just 
        # use the inital array, and start the search from the indices that we have yet 
        # visited
        taken = [False]*len(accounts)
        to_merge = []

        for root in range(len(accounts)):
            if taken[root]==True: continue
            taken[root]=True
            # from now on, we want to spark BFS
            will_merge=[root]
            visited = set()
            q = deque()
            q.append(root)
            while q:
                cur = q.popleft()
                if cur in visited: continue
                visited.add(cur)
                if isinstance(cur, int): #ew but necessary here
                    will_merge.append(cur)
                    taken[cur]=True
                # common to both email and index, we keep exploring 
                for val in adj[cur]:
                        if val not in visited:
                            q.append(val)
            # after the bfs, we have a set of users that are the same (by index), we push
            to_merge.append(will_merge)
        
        # now we should have a disjoint list of all accounts to merge, we'll
        # use dual list/set to easily merge, sort and then complete
        sol = []
        for users_list in to_merge:
            email_set = set()
            email_list = []
            name = accounts[users_list[0]][0] # we take the 1st name, they should all be 
            # the same (assumption)
            # this should built a un-repeated email_list
            for idx in users_list:
                emails = accounts[idx][1:]
                for email in emails:
                    if email in email_set: continue
                    email_set.add(email)
                    email_list.append(email)
            email_list.sort()
            sol.append([name] + email_list)
        return sol
            


        


            