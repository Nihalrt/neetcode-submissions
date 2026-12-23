import heapq
from collections import Counter, deque
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        track = {}
        for t in tasks:
            track[t] = track.get(t, 0)+1
        values = [cnt for cnt in track.values()]
        heapq.heapify_max(values)
        cooldown = deque()
        time = 0

        while cooldown or values:
            time+=1
            if values:
                count = heapq.heappop_max(values) - 1
                if count!=0:
                    cooldown.append((count, time+n))
            
            if cooldown and cooldown[0][1] == time:
                count,_ = cooldown.popleft()
                heapq.heappush_max(values, count)
        del values
        return time

