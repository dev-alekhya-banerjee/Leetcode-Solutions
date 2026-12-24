class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        n=len(fruits)
        maxi=-1
        low=0
        D={}
        for high in range(n):
            D[fruits[high]]=D.get(fruits[high],0)+1
            while len(D)>2:
                D[fruits[low]]-=1
                if D[fruits[low]]==0:
                    del D[fruits[low]]
                low+=1
            if len(D)<=2:
                length=high-low+1
                maxi=max(maxi,length)
        return maxi
        