// LeetCode #2571: Minimum Operations to Reduce an Integer to 0 -- the ★
// arm's greedy from the lowest bit, benched; mirrors ops.kara.
package main

import "fmt"

func minOperations(n int64) int64 {
	var ops int64
	for n > 0 {
		if n&1 == 0 {
			n >>= 1
		} else if n&3 == 3 {
			n++
			ops++
		} else {
			n--
			ops++
		}
	}
	return ops
}

var seed int64 = 2571

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wide() int64 {
	hi := nextRandom()
	return hi*32768 + nextRandom()
}

func main() {
	const count = 300000
	nums := make([]int64, count)
	for i := range nums {
		nums[i] = wide()%100000 + 1
	}
	var check int64
	for pass := int64(0); pass < 20; pass++ {
		for j := 0; j < 1000; j++ {
			at := wide() % count
			nums[at] = wide()%100000 + 1
		}
		start := check % count
		for i := int64(0); i < count; i++ {
			check = (check*31 + minOperations(nums[(start+i)%count]) + pass) % 1000000007
		}
	}
	fmt.Printf("20 passes over 300000 numbers to 10^5: checksum %d\n", check)
}
