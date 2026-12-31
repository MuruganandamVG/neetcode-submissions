class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows=len(heights)
        cols=len(heights[0])

        pac=[[False]*cols for _ in range(rows)]
        atl=[[False]*cols for _ in range(rows)]

        directions=[(1,0),(-1,0),(0,1),(0,-1)]

        def dfs(r,c,Visited):
            Visited[r][c]=True

            for dr,dc in directions:
                nr=r+dr
                nc=c+dc
                if (0<=nr<rows and 0<=nc<cols) and (not Visited[nr][nc] and heights[nr][nc] >= heights[r][c] ) :
                    
                    dfs(nr,nc,Visited)


        for col in range(cols):
            dfs(0,col,pac)
            dfs(rows-1,col,atl)
        
        for row in range(rows):
            dfs(row,0,pac)
            dfs(row,cols-1,atl)


        res=[]
        for i in range(rows):
            for j in range(cols):
                if pac[i][j]==True and atl[i][j]==True:
                    res.append([i,j])

        return res

            

        