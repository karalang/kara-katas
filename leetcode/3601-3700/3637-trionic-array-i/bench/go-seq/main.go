// Bench for LeetCode #3637: the star
// arm on 20000 queries, each at the
// constraint ceiling of n = 100,
// generated in the loop from the LCG
// seeded 3637 -- state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- continuing
// across queries. Each query draws a
// kind, then the first and middle
// segment lengths a and b, each
// uniform in 20..39 steps (the last
// segment takes the remaining
// 99 - a - b steps), then one step
// size uniform in 1..3 per step,
// walking up from -300, then down,
// then up. Kind 0 is trionic as
// built; kind 1 flips the very last
// step down, so the array rises,
// falls, rises and falls once at the
// end and is not trionic, while the
// scan still walks the whole array
// either way. Values stay within
// -400..0, inside the -1000..1000
// constraint range. Generation is
// inside the timed region for every
// implementation. The sink folds
// every answer bit as check =
// (check * 131 + bit) % 1000000007
// and prints "20000 cases: checksum
// N".
//

package main

import "fmt"

func isTrionic(nums []int64) bool {
	n := int64(len(nums))
	if n < 4 {
		return false
	}
	var i int64
	for i+1 < n && nums[i] < nums[i+1] {
		i++
	}
	if i == 0 {
		return false
	}
	p := i
	for i+1 < n && nums[i] > nums[i+1] {
		i++
	}
	if i == p || i == n-1 {
		return false
	}
	for i+1 < n && nums[i] < nums[i+1] {
		i++
	}
	return i == n-1
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func main() {
	var state int64 = 3637
	var check int64
	for q := 0; q < 20000; q++ {
		kind := nextRandom(&state) % 2
		a := 20 + nextRandom(&state)%20
		b := 20 + nextRandom(&state)%20
		c := 99 - a - b
		cur := int64(-300)
		nums := make([]int64, 0, 100)
		nums = append(nums, cur)
		for i := int64(0); i < a; i++ {
			cur += 1 + nextRandom(&state)%3
			nums = append(nums, cur)
		}
		for i := int64(0); i < b; i++ {
			cur -= 1 + nextRandom(&state)%3
			nums = append(nums, cur)
		}
		for i := int64(0); i < c; i++ {
			step := 1 + nextRandom(&state)%3
			if kind == 1 && i == c-1 {
				cur -= step
			} else {
				cur += step
			}
			nums = append(nums, cur)
		}
		var got int64
		if isTrionic(nums) {
			got = 1
		}
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("20000 cases: checksum %d\n", check)
}
