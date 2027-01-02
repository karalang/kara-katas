// Bench for LeetCode #3732: the star arm on
// 5000 cases generated in the loop, each 512
// values in -100000..100000 from the LCG seeded
// 3732 (state = (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536; two draws
// a, b per value, value = (a * 32768 + b) %
// 200001 - 100000), continuing across cases.
// Each case keeps the two largest absolute
// values in one pass and multiplies them by
// 100000; generation is inside the timed region
// for every implementation. The sink folds each
// answer with fold(check, ans) = ((check * 131
// + ans) % 1000000007 + 1000000007) %
// 1000000007 and prints "5000 cases: checksum
// N". Untested: no Go toolchain here.

package main

import "fmt"

func maxProduct(nums []int64) int64 {
	if len(nums) < 3 {
		return 0
	}
	var top, second int64
	for _, v := range nums {
		x := v
		if x < 0 {
			x = -x
		}
		if x > top {
			second = top
			top = x
		} else if x > second {
			second = x
		}
	}
	return top * second * 100000
}

func main() {
	var seed int64 = 3732
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	var check int64
	for c := 0; c < 5000; c++ {
		nums := make([]int64, 0, 512)
		for t := 0; t < 512; t++ {
			a := next()
			b := next()
			nums = append(nums,
				(a*32768+b)%200001-100000)
		}
		check = ((check*131+
			maxProduct(nums))%1000000007 +
			1000000007) % 1000000007
	}
	fmt.Printf("5000 cases: checksum %d\n", check)
}
