class Solution:
    def reorganizeString(self, s: str) -> str:
        counter = {}
        for char in s:
            counter[char] = counter.get(char, 0) + 1

        # Se una lettera occupa più della metà è impossibile riorganizzare 
        if max(counter.values()) > (len(s) + 1) // 2:
            return ""

        heap = []   #max-heap -> negative nums
        for (letter, count) in counter.items():
            heap.append((-count, letter))
        heapq.heapify(heap)
        
        temp = None
        res = []

        while heap:
            cnt, letter = heapq.heappop(heap)
            res.append(letter)
            cnt += 1
            if temp:
                heapq.heappush(heap, temp)
                temp = None
            if cnt != 0:
                temp = (cnt, letter)
        
        if temp:
            res.append(temp[1])

        return "".join(res) 





