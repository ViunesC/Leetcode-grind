class Solution:
    """
    Leetcode 433: Minimum Genetic Mutation
    """

    def minMutation(self, startGene: str, endGene: str, bank: list[str]) -> int:
        self.bank = set(bank)
        self.visited = set()

        return self.minMutUtil(startGene, endGene)


    def minMutUtil(self, startGene: str, endGene: str) -> int:
        if startGene == endGene:
            return 0

        min_muts = float('inf')

        for i in range(8):
            for chr in ['A', 'C', 'G', 'T']:
                newGene = startGene[:i] + chr + startGene[i+1:]

                if newGene in self.bank and newGene not in self.visited:
                    self.visited.add(newGene)
                    
                    count = self.minMutUtil(newGene, endGene)
                    min_muts = min(count, min_muts) if count != -1 else min_muts
                    self.visited.remove(newGene)

        return int(min_muts) + 1 if min_muts != float('inf') else -1