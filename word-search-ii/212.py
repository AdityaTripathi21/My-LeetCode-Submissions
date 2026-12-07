"""we could use dfs brute force, however if words share prefixes in their letters, then we unnecessarily walk through the same paths, we can use a Trie to optimize this. 
"""
class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None

class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        root = TrieNode()

        # add word to Trie
        for word in words:
            node = root
            for c in word:
                if c not in node.children:
                    node.children[c] = TrieNode()
                node = node.children[c]
            node.word = word    # type: ignore
        
        rows, cols = len(board), len(board[0])
        found = []
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]


        def dfs(r, c, parent):
            letter = board[r][c]
            node = parent.children[letter]

            if node.word is not None:
                found.append(node.word)
                node.word = None
            
            board[r][c] = "#"
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < rows
                    and 0 <= nc < cols
                    and board[nr][nc] in node.children
                ):
                    dfs(nr, nc, node)
            board[r][c] = letter

            if node.word is None and not node.children:
                del parent.children[letter]

        for r in range(rows):
            for c in range(cols):
                letter = board[r][c]
                if letter in root.children:
                    dfs(r, c, root)
        
        return found
