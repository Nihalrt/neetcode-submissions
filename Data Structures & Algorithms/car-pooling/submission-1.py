import heapq
class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        car_members = []
        min_heap=[]
        current_capacity = 0

        for t in trips:
            heapq.heappush(min_heap, (t[1], t[0], t[2]))
        

        while min_heap:
            from_point, numPassengers, to_point = heapq.heappop(min_heap)
            while car_members and car_members[0][0]<=from_point:
                current_capacity-=car_members[0][1]
                heapq.heappop(car_members)
            current_capacity+=numPassengers
            if current_capacity > capacity:
                return False
            heapq.heappush(car_members, (to_point, numPassengers))
        return True


                



        