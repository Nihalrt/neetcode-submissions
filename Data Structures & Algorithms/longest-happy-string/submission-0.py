import heapq
class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        max_heap = []
        prev = None
        result = ""
        if a>0: heapq.heappush_max(max_heap, (a, 'a'))
        if b>0: heapq.heappush_max(max_heap, (b, 'b'))
        if c>0: heapq.heappush_max(max_heap, (c, 'c'))

        while max_heap:
            count, char = heapq.heappop_max(max_heap)
            if len(result) >= 2 and result[-1]==result[-2]==char:
                prev = (count, char)
            else:
                result+=char
                count-=1
                if prev is not None:
                    prev_count, prev_char = prev
                    heapq.heappush_max(max_heap,(prev_count, prev_char))
                    prev=None
                if count>0:
                    heapq.heappush_max(max_heap,(count, char))

                    
        return result





        