// LeetCode #2562 bench, Go: the ★ arm (two pointers, each pair joined by
// shifting the first left by the last one's digits) over 2000 arrays of
// 999 numbers, 10 passes.
package main

import "fmt"

var seed int64 = 2562

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func shift(x int64) int64 {
	p := int64(10)
	for p <= x {
		p *= 10
	}
	return p
}

func concVal(nums []int64) int64 {
	var value int64
	i, j := 0, len(nums)-1
	for i < j {
		value += nums[i]*shift(nums[j]) + nums[j]
		i++
		j--
	}
	if i == j {
		value += nums[i]
	}
	return value
}

func main() {
	arrays := make([][]int64, 2000)
	for a := range arrays {
		arrays[a] = make([]int64, 999)
		for i := range arrays[a] {
			arrays[a][i] = nextRandom()%10000 + 1
		}
	}
	n := int64(len(arrays))
	var check int64
	for pass := int64(0); pass < 10; pass++ {
		for a := range arrays {
			arrays[a][nextRandom()%999] += pass
		}
		start := check % n
		for i := int64(0); i < n; i++ {
			v := concVal(arrays[(start+i)%n])
			check = (check*31 + v + pass) % 1000000007
		}
	}
	fmt.Printf("10 passes over 2000 arrays of 999 numbers: checksum %d\n", check)
}
