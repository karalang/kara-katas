// LeetCode #2574: Left and Right Sum Differences -- the ★ arm's one walk
// against the total, benched; mirrors diff.kara.
package main

import "fmt"

const mod = 1000000007

func leftRightDifference(nums []int64) []int64 {
	var total int64
	for _, x := range nums {
		total += x
	}
	var left int64
	answer := make([]int64, 0)
	for _, x := range nums {
		right := total - left - x
		d := left - right
		if d < 0 {
			d = -d
		}
		answer = append(answer, d)
		left += x
	}
	return answer
}

var seed int64 = 2574

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	arrays := make([][]int64, 100)
	for a := range arrays {
		arrays[a] = make([]int64, 2000)
		for i := range arrays[a] {
			arrays[a][i] = nextRandom()%30000 + 1
		}
	}
	count := int64(len(arrays))
	var check int64
	for pass := int64(0); pass < 300; pass++ {
		for a := range arrays {
			at := nextRandom() % 2000
			arrays[a][at] = nextRandom()%30000 + 1
		}
		start := check % count
		for i := int64(0); i < count; i++ {
			answer := leftRightDifference(arrays[(start+i)%count])
			var sum int64
			for _, d := range answer {
				sum += d
			}
			check = (check*31 + sum%mod + pass) % mod
		}
	}
	fmt.Printf("300 passes over 100 arrays of 2000 numbers: checksum %d\n", check)
}
