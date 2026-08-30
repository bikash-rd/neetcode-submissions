class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        sorted_s1 = sorted(s1)
        for i in range(len(s2)-len(s1)+1):
            sorted_chunk_s2 = sorted(s2[i:i+len(s1)])
            if sorted_chunk_s2 == sorted_s1:
                return True
        return False

                

        