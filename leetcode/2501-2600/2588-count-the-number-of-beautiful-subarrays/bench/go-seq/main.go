// LeetCode #2588: Count the Number of Beautiful Subarrays -- the ★ arm in
// Go, benched: the same prefix XORs counted in a built-in map and the
// same workload as beautiful.kara.
package main

import "fmt"

func beautifulSubarrays(nums []int64) int64 {
	seen := map[int64]int64{0: 1}
	var prefix, count int64
	for _, x := range nums {
		prefix ^= x
		earlier := seen[prefix]
		count += earlier
		seen[prefix] = earlier + 1
	}
	return count
}

var seed int64 = 2588

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wide() int64 {
	hi := nextRandom()
	return hi*32768 + nextRandom()
}

func main() {
	arrays := make([][]int64, 4)
	for a := range arrays {
		arrays[a] = make([]int64, 100000)
		for i := range arrays[a] {
			arrays[a][i] = nextRandom() % 1024
		}
	}
	count := int64(len(arrays))
	var check int64
	for pass := int64(0); pass < 30; pass++ {
		for a := range arrays {
			at := wide() % 100000
			arrays[a][at] = nextRandom() % 1024
		}
		start := check % count
		for i := int64(0); i < count; i++ {
			check = (check*31 + beautifulSubarrays(arrays[(start+i)%count]) + pass) % 1000000007
		}
	}
	fmt.Printf("30 passes over 4 arrays of 100000 values: checksum %d\n", check)
}
