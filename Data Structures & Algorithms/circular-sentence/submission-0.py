class Solution:
    def isCircularSentence(self, sentence: str) -> bool:
        if sentence[0] != sentence[-1]:
            return False

        for i, ch in enumerate(sentence):
            if ch == " " and sentence[i - 1] != sentence[i + 1]:
                return False

        return True