class Solution(object):
    def countMatches(self, items, ruleKey, ruleValue):
        """
        :type items: List[List[str]]
        :type ruleKey: str
        :type ruleValue: str
        :rtype: int
        """
        if ruleKey=="type":
            ic=0
        elif ruleKey == "color":
            ic=1
        else:
            ic=2        
        c=0
        for i in range(len(items)):
            for j in range(len(items[i])):
                if ic==0:
                    if items[i][0]==ruleValue:
                        c+=1
                        break
                elif ic==1:
                    if items[i][1]==ruleValue:
                        c+=1
                        break
                else:
                    if items[i][2]==ruleValue:
                        c+=1    
                        break            
        return c            