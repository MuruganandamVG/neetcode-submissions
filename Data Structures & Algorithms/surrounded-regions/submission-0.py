class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows=len(board)
        cols=len(board[0])
        Visited=[[False]*cols for _ in range(rows)]
        directions=[(1,0),(-1,0),(0,1),(0,-1)]

        def dfs(r,c):
            Visited[r][c]=True
            for dr,dc in directions:
                nr=r+dr
                nc=c+dc
                if 0<=nr<rows and 0<=nc<cols and board[nr][nc]=='O' and not Visited[nr][nc]:
                    dfs(nr,nc)
        
        for r in range(rows):
            if board[r][0]=="O":
                dfs(r,0)
            if board[r][cols-1]=='O':
                dfs(r,cols-1)

        for c in range(cols):
            if board[0][c]=='O':
                dfs(0,c)
            if board[rows-1][c]=='O':
                dfs(rows-1,c)

        for r in range(rows):
            for c in range(cols):
                if board[r][c]=='O' and not Visited[r][c]:
                    board[r][c]='X'
        

        
        