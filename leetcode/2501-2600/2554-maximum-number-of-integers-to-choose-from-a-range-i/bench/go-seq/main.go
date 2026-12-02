// LeetCode #2554 bench, Go: the ★ arm (the smallest allowed integers
// taken while the sum stays within maxSum, the banned values in a map)
// over 200 cases with n = 10000, 5 passes.
package main

import "fmt"

var seed int64 = 2554

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func maxCount(banned []int64, n, maxSum int64) int64 {
	barred := make(map[int64]struct{}, len(banned))
	for _, b := range banned {
		barred[b] = struct{}{}
	}
	var sum, count int64
	for i := int64(1); i <= n; i++ {
		if _, ok := barred[i]; ok {
			continue
		}
		if sum+i > maxSum {
			break
		}
		sum += i
		count++
	}
	return count
}

func main() {
	cases := make([][]int64, 200)
	for c := range cases {
		cases[c] = make([]int64, 5000)
		for i := range cases[c] {
			cases[c][i] = nextRandom()%10000 + 1
		}
	}
	n := int64(len(cases))
	var check int64
	for pass := int64(0); pass < 5; pass++ {
		start := check % n
		maxSum := 1000000 + pass*10000000
		for i := int64(0); i < n; i++ {
			a := maxCount(cases[(start+i)%n], 10000, maxSum)
			check = (check*31 + a + pass) % 1000000007
		}
	}
	fmt.Printf("5 passes over 200 cases with n = 10000: checksum %d\n", check)
}
