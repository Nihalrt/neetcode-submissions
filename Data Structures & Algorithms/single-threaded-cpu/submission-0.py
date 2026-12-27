import heapq
class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        minheap = []
        answer = []

        for i, (e_time, p_time) in enumerate(tasks):
            heapq.heappush(minheap, (e_time, p_time, i))

        avail = []
        answer = []
        time = 0

        while minheap or avail:
            if not avail and time < minheap[0][0]:
                time = minheap[0][0]
            
            while minheap and minheap[0][0] <= time:
                e_time, p_time, i = heapq.heappop(minheap)
                heapq.heappush(avail, (p_time, i))
            
            p_time, i = heapq.heappop(avail)
            time+=p_time
            answer.append(i)
        
        return answer

        
        
        


        
        
        
        



        