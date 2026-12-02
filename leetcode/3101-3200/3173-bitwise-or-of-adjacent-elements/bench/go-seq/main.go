// Mirror of adjacent.kara's bench (the ★ arm).
package main

import "fmt"

var seed int64 = 3173

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func orArray(nums []int64) []int64 {
	answer := make([]int64, 0)
	for i := 0; i < len(nums)-1; i++ {
		answer = append(answer, nums[i]|nums[i+1])
	}
	return answer
}

func main() {
	arrays := make([][]int64, 40000)
	for a := range arrays {
		arrays[a] = make([]int64, 100)
		for i := range arrays[a] {
			arrays[a][i] = nextRandom() % 101
		}
	}
	var total, check int64
	for r := 0; r < 6; r++ {
		for _, nums := range arrays {
			for _, v := range orArray(nums) {
				total += v
				check = (check*31 + v) % 1000000007
			}
		}
	}
	fmt.Printf("40000 arrays of 100 values, 6 rounds: ORs sum %d, checksum %d\n", total, check)
}
