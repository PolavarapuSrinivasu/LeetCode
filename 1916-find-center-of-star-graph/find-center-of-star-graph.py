class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        center = edges[0][0]
        flag = False

        for i in range(1, len(edges)):
            if edges[i][0] == center or edges[i][1] == center:
                flag = True
                break

        if flag == False:
            center = edges[0][1]

        return center
            
