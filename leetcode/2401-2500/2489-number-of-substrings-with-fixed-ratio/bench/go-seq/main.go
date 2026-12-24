// LeetCode #2489 bench -- Go: the star arm (prefix balance
// counted in a map) on 400 random cases from the LCG:
// 1..10000 bits each, then a ratio from the five-pair
// table.
package main

import "fmt"

func fixedRatio(s string, num1, num2 int64) int64 {
	seen := map[int64]int64{0: 1}
	var balance, count int64
	for i := 0; i < len(s); i++ {
		if s[i] == '0' {
			balance += num2
		} else {
			balance -= num1
		}
		count += seen[balance]
		seen[balance]++
	}
	return count
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	ratios := [5][2]int64{{1, 1}, {1, 2}, {2, 1}, {2, 3}, {3, 2}}
	var seed int64 = 2489
	var check int64
	for c := 0; c < 400; c++ {
		n := 1 + nextRandom(&seed)%10000
		bytes := make([]byte, 0, n)
		for i := int64(0); i < n; i++ {
			bytes = append(bytes, byte('0'+nextRandom(&seed)%2))
		}
		idx := nextRandom(&seed) % 5
		got := fixedRatio(string(bytes), ratios[idx][0], ratios[idx][1])
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("400 random cases: checksum %d\n", check)
}
