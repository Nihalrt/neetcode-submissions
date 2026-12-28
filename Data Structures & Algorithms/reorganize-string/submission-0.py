import heapq
class Solution:
    def reorganizeString(self, s: str) -> str:
        tracker = {}
        result = ""
        max_heap = []
        prev = None


        for i in range(len(s)):
            tracker[s[i]] = tracker.get(s[i], 0) + 1
        
        for char, count in tracker.items():
            heapq.heappush_max(max_heap, (count,char))
        
        while max_heap:
            count, char = heapq.heappop_max(max_heap)
            result+=char
            count-=1
            if prev!=None:
                prev_count, prev_char = prev
                heapq.heappush_max(max_heap,(prev_count, prev_char))
                prev = None
            if count>0:
                prev = (count, char)

        if len(result)!=len(s):
            return ""
        return result
            
        

        