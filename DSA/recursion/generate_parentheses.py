def generate_parenthesis(n):
    result = []
    def dfs(open=0,close=0,path=''):
        if  open  == n and close == n :
            result.append(path)
            # (()) ()()
            return
        if open<n:
            dfs(open+1,close,path + "(")
        if close<open:
            dfs(open,close+1,path + ")")
    dfs()
    return result


for n in [1, 2, 3]:
    print(f"n={n}:", generate_parenthesis(n))