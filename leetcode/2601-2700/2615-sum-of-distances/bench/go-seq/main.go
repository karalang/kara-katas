// LeetCode #2615: Sum of Distances -- the ★ arm in Go, benched: the
// indices grouped by value in a map, each group answered from the sums
// before and after each place, and the same workload as dist.kara.
package main

import "fmt"

var seed int64 = 2615

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func distance(nums []int64) []int64 {
	groups := map[int64][]int64{}
	for i, x := range nums {
		groups[x] = append(groups[x], int64(i))
	}
	answer := make([]int64, len(nums))
	for _, places := range groups {
		var after, before int64
		for _, p := range places {
			after += p
		}
		m := int64(len(places))
		for k, p := range places {
			k := int64(k)
			after -= p
			answer[p] = p*k - before + after - p*(m-k-1)
			before += p
		}
	}
	return answer
}

func main() {
	const n = 50000
	nums := make([]int64, n)
	for i := range nums {
		nums[i] = nextRandom()%1000 + 1
	}
	var check int64
	for pass := int64(0); pass < 200; pass++ {
		for j := 0; j < 50; j++ {
			hi := nextRandom()
			at := (hi*32768 + nextRandom()) % n
			nums[at] = nextRandom()%1000 + 1
		}
		var total int64
		for _, x := range distance(nums) {
			total += x
		}
		check = (check*31 + total%1000000007 + pass) % 1000000007
	}
	fmt.Printf("200 passes over 50000 numbers: checksum %d\n", check)
}
