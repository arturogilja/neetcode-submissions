class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList or not beginWord or not endWord or not wordList:
            return 0

        n = len(beginWord)

        combination_map = collections.defaultdict(list)
        for word in wordList:
            for i in range(n):
                combination_map[word[:i] + '*' + word[i+1:]].append(word)

        queue = collections.deque([(beginWord, 1)])
        visited = set([beginWord])

        while queue:
            current, level = queue.popleft()

            for i in range(n):
                intermediate_word = current[:i] + '*' + current[i+1:]

                for word in combination_map[intermediate_word]:
                    if word == endWord:
                        return level + 1

                    if word not in visited:
                        queue.append((word, level + 1))

                combination_map[intermediate_word] = []

        return 0