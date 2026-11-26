class solutions:
    def twosum(self, nums:list[int], target: int) -> list[int]:
        numMap = {}
        n = len(nums)
        for i in range(n):
            complement = target - nums[i]
            if complement in numMap:
                return [numMap[complement], i]
            numMap[nums[i]] = i
        return []
    
    # 2026/04/25
    def twosum(self, nums:list[int], target: int) -> list[int]:
        numMaps = {}
        n = len(nums)
        
        for i in range(n):
            complement = target - nums[i]
            if complement in numMaps:
                return [numMaps[complement], i]
            numMaps[nums[i]] = i
        return []

    # 2026/04/25
    def twosum(self, nums:list[int], target: int) -> list[int]:
        numMaps = {}
        n = len(nums)
        
        for i in range(n):
            complement = target - nums[i]
            if complement in numMaps:
                return [numMaps[complement], i]
            numMaps[nums[i]] = i
        return []
    
    # 2026/04/25
    def twosum(self, nums:list[int], target: int) -> list[int]:
        numMaps = {}
        n = len(nums)
        
        for i in range(n):
            complement = target - nums[i]
            if complement in numMaps:
                return [numMaps[complement], i]
            numMaps[nums[i]] = i
        return []
    
    # 2026/04/30
    def twosum(self, nums:list[int], target: int) -> list[int]:
        numMaps = {}
        n = len(nums)
        
        for i in range(n):
            complement = target - nums[i]
            if complement in numMaps:
                return [numMaps[complement], i]
            numMaps[nums[i]] = i
        return []
    
    # 2026/11/11.1
    def twosum(self, nums:list[int], target: int) -> list[int]:
        # ターゲットの値を作る数値群のインデックスをリスト形式で返す。
        # Inputの数値(①)と、（ターゲットの値-Inputの値）(②)の値を辞書とするMap()を作る。
        # Inputの値と
        numMaps = {}
        n = len(nums)
        
        for i in range(n):
            complement = target - nums[i]
            if complement in numMaps:
                return [numMaps[complement], i]
            numMaps[nums[i]] = i
        return []
    
    # 2026.11.26
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        """
        
        """