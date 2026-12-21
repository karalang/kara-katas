// LeetCode #1426 bench -- Go: the star arm (map membership) on 200
// rounds of 100000 numbers from 0 to 10000, drawn from the LCG.
package main

import "fmt"

func countElements(arr []int32) int32 {
	seen := make(map[int32]bool, len(arr))
	for _, x := range arr {
		seen[x] = true
	}
	var count int32
	for _, x := range arr {
		if seen[x+1] {
			count++
		}
	}
	return count
}

func main() {
	var seed int64 = 1426
	var check int64
	for round := 0; round < 200; round++ {
		arr := make([]int32, 100000)
		for i := range arr {
			seed = (seed*1103515245 + 12345) % 2147483648
			arr[i] = int32((seed / 65536) % 10001)
		}
		check = (check*131 + int64(countElements(arr))) % 1000000007
	}
	fmt.Printf("200 rounds of 100000 numbers: checksum %d\n", check)
}
