class Solution:
    def multiply(self, num1, num2):
        if num1 == "0" or num2 == "0":
            return "0"
        m, n = len(num1), len(num2)
        res = [0] * (m + n)
        for i in range(m-1, -1, -1):
            for j in range(n-1, -1, -1):
                mul = int(num1[i]) * int(num2[j])
                p1, p2 = i + j, i + j + 1
                sum_ = mul + res[p2]
                res[p2] = sum_ % 10
                res[p1] += sum_ // 10
        # Skip leading zeros
        result = []
        for num in res:
            if not (len(result) == 0 and num == 0):
                result.append(str(num))
        return ''.join(result) if result else "0"

# Example usage:
if __name__ == "__main__":
    print(Solution().multiply("2", "3"))        # Output: "6"
    print(Solution().multiply("123", "456"))    # Output: "56088" 