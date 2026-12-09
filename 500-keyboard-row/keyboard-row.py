class Solution(object):
    def findWords(self, words):
        """
        :type words: List[str]
        :rtype: List[str]
        """
        # l=[]
        # for i in words:
        #     if i in ("qwertyuiop"):
        #         l.append(i)
        #     elif i in ("asdfghjkl"):
        #         l.append(i)
        #     elif i in ("zxcvbnm"):
        #         l.append(i)
        # return l                
        l = []
        row1 = "qwertyuiop"
        row2 = "asdfghjkl"
        row3 = "zxcvbnm"

        for i in words:
            word = i.lower()

            if all(ch in row1 for ch in word):
                l.append(i)

            elif all(ch in row2 for ch in word):
                l.append(i)

            elif all(ch in row3 for ch in word):
                l.append(i)

        return l
