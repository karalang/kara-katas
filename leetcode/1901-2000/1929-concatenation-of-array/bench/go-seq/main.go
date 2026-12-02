// LeetCode #1929: Concatenation of Array -- bench: the ★ arm over 20 lists of
// 1000 numbers built once, 1000000 calls
package main

import "fmt"

func getConcatenation(nums []int64) []int64 {
	ans := make([]int64, len(nums), 2*len(nums))
	copy(ans, nums)
	ans = append(ans, nums...)
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(1929)
	lists := [][]int64{}
	for k := 0; k < 20; k++ {
		l := make([]int64, 1000)
		for j := range l {
			l[j] = 1 + nextRandom(&seed)%1000
		}
		lists = append(lists, l)
	}
	check := int64(0)
	for i := int64(0); i < 1000000; i++ {
		ans := getConcatenation(lists[(check+i)%20])
		check = (check*31 + ans[(check+7*i)%2000]) % 1000000007
	}
	fmt.Printf("1000000 calls: checksum %d\n", check)
}
