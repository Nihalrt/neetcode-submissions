import heapq
class Twitter:
    def __init__(self):
        self.count = 0
        self.followMap = defaultdict(set)
        self.tweetMap = defaultdict(list)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetMap[userId].append([self.count, tweetId])
        self.count+=1

    def getNewsFeed(self, userId: int) -> List[int]:
        result = []
        maxheap = []

        self.followMap[userId].add(userId)
        for followeeId in self.followMap[userId]:
            if followeeId in self.tweetMap:
                index = len(self.tweetMap[followeeId]) - 1
                count, tweetId = self.tweetMap[followeeId][index]
                maxheap.append([count, tweetId, followeeId, index-1])
        
        heapq.heapify_max(maxheap)

        while maxheap and len(result) < 10:
            count, tweetId, followeeId, index = heapq.heappop_max(maxheap)
            result.append(tweetId)
            if index >= 0:
                count, tweetId = self.tweetMap[followeeId][index]
                heapq.heappush_max(maxheap, [count, tweetId, followeeId, index-1])
                
        return result 

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followMap[followerId]:
            self.followMap[followerId].remove(followeeId)



        
