import heapq

class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        # check che i count siano maggiori di 0
        heap = [(-cnt, letter) for cnt, letter in ((a, 'a'), (b, 'b'), (c, 'c')) if cnt > 0]
        heapq.heapify(heap)
        stack = []

        temp = None

        while heap:
            cnt, letter = heapq.heappop(heap)

            if len(stack) >= 2 and stack[-1] == stack[-2] == letter:
                # sarebbe la terza di fila: la metto da parte
                temp = (cnt, letter)
            else:
                stack.append(letter)
                cnt += 1                       # i conteggi sono negativi
                if cnt != 0:
                    heapq.heappush(heap, (cnt, letter))

                if temp:                       # la lettera in panchina può tornare
                    heapq.heappush(heap, temp)
                    temp = None

        return "".join(stack)


        