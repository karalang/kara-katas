// LeetCode #2640: Find the Score of All Prefixes of an Array -- the ★ arm
// in Go, benched: one walk keeping the largest number so far and the score
// so far, and the same workload as score.kara.
package main

import "fmt"

var seed int64 = 2640

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wide() int64 {
	hi := nextRandom()
	return hi*32768 + nextRandom()
}

func findPrefixScore(nums []int64) []int64 {
	answer := make([]int64, 0)
	var largest, score int64
	for _, x := range nums {
		if x > largest {
			largest = x
		}
		score += x + largest
		answer = append(answer, score)
	}
	return answer
}

func main() {
	const n = 100000
	nums := make([]int64, n)
	for i := range nums {
		nums[i] = wide()%1000000 + 1
	}
	var check int64
	for pass := int64(0); pass < 3000; pass++ {
		for k := 0; k < 100; k++ {
			at := wide() % n
			nums[at] = wide()%1000000 + 1
		}
		var total int64
		for _, s := range findPrefixScore(nums) {
			total += s
		}
		check = (check*31 + total%1000000007 + pass) % 1000000007
	}
	fmt.Printf("3000 passes over 100000 numbers: checksum %d\n", check)
}
