package main

import "fmt"

func shuffle(nums []int32, n int) []int32 {
	var out []int32
	for i := 0; i < n; i++ {
		out = append(out, nums[i])
		out = append(out, nums[i+n])
	}
	return out
}

var seed int64 = 1470

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	arrays := make([][]int32, 1000)
	for p := range arrays {
		arrays[p] = make([]int32, 1000)
		for i := range arrays[p] {
			arrays[p][i] = int32(1 + nextRandom()%1000)
		}
	}
	var check int64
	for pass := int64(0); pass < 200; pass++ {
		for p := 0; p < 1000; p++ {
			k := check % 1000
			arrays[p][k] = int32(1 + (check/7)%1000)
			got := shuffle(arrays[p], 500)
			var s int64
			for j, x := range got {
				s += int64(x) * int64(j+1)
			}
			check = (check*31 + s + pass) % 1000000007
		}
	}
	fmt.Printf("200 passes over 1000 arrays of 1000 values: checksum %d\n", check)
}
