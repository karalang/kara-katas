// LeetCode #2450 bench -- Go: the star arm (closed form
// 2^(n - k + 1) by binary exponentiation) on 2000 random
// cases from the LCG: 1..10000 bits each, k uniform in 1..n.
// The arm itself only reads the length, so this mostly
// measures generating the strings.
package main

import "fmt"

func countDistinctStrings(s string, k int64) int64 {
	exp := int64(len(s)) - k + 1
	var base int64 = 2
	var ans int64 = 1
	for exp > 0 {
		if exp%2 == 1 {
			ans = ans * base % 1000000007
		}
		base = base * base % 1000000007
		exp /= 2
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2450
	var check int64
	for c := 0; c < 2000; c++ {
		n := 1 + nextRandom(&seed)%10000
		bytes := make([]byte, 0, n)
		for i := int64(0); i < n; i++ {
			bytes = append(bytes, byte('0'+nextRandom(&seed)%2))
		}
		s := string(bytes)
		k := 1 + nextRandom(&seed)%n
		got := countDistinctStrings(s, k)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("2000 random cases: checksum %d\n", check)
}
