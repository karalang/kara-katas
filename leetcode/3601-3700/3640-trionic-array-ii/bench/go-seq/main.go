// Bench for LeetCode #3640: the star
// arm on 20 queries, each at the
// constraint ceiling of n = 100000,
// generated in the loop from the LCG
// seeded 3640 -- state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- continuing
// across queries. Each query draws a
// kind, then the first and middle
// segment lengths a and b, each uniform
// in 20000..39999 steps (the last
// segment takes the remaining 99999 - a
// - b steps), then one step size
// uniform in 1..3 per step, walking up
// from -30000, then down, then up. Kind
// 0 is trionic as built; kind 1 flips
// the very last step down, trimming the
// best final segment by one step while
// the scan still walks the whole array
// either way. Values stay within about
// -90000..90000, inside the constraint
// range, and every query has a trionic
// subarray. Generation is inside the
// timed region for every
// implementation. The sink folds every
// answer as check = (check * 131 +
// answer + 400000000000000) %
// 1000000007 and prints "20 cases:
// checksum N".

package main

import "fmt"

const neg int64 = -400000000000000

func maxSumTrionic(nums []int64) int64 {
	if len(nums) < 4 {
		return neg
	}
	ans := neg
	var up1, down, up2 int64
	var hasUp1, hasDown, hasUp2 bool
	for i := 1; i < len(nums); i++ {
		if nums[i] > nums[i-1] {
			newUp2 := neg
			newHasUp2 := false
			if hasDown {
				if down+nums[i] > newUp2 {
					newUp2 = down + nums[i]
				}
				newHasUp2 = true
			}
			if hasUp2 {
				if up2+nums[i] > newUp2 {
					newUp2 = up2 + nums[i]
				}
				newHasUp2 = true
			}
			cand := nums[i-1] + nums[i]
			if hasUp1 && up1+nums[i] > cand {
				cand = up1 + nums[i]
			}
			up1 = cand
			hasUp1 = true
			hasDown = false
			up2 = newUp2
			hasUp2 = newHasUp2
			if hasUp2 && up2 > ans {
				ans = up2
			}
		} else if nums[i] < nums[i-1] {
			newDown := neg
			newHasDown := false
			if hasUp1 {
				if up1+nums[i] > newDown {
					newDown = up1 + nums[i]
				}
				newHasDown = true
			}
			if hasDown {
				if down+nums[i] > newDown {
					newDown = down + nums[i]
				}
				newHasDown = true
			}
			down = newDown
			hasDown = newHasDown
			hasUp1 = false
			hasUp2 = false
		} else {
			hasUp1 = false
			hasDown = false
			hasUp2 = false
		}
	}
	return ans
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func main() {
	var state int64 = 3640
	var check int64
	for q := 0; q < 20; q++ {
		kind := nextRandom(&state) % 2
		a := 20000 + nextRandom(&state)%20000
		b := 20000 + nextRandom(&state)%20000
		c := 99999 - a - b
		cur := int64(-30000)
		nums := make([]int64, 0, 100000)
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
		check = (check*131 +
			maxSumTrionic(nums) +
			400000000000000) % 1000000007
	}
	fmt.Printf("20 cases: checksum %d\n", check)
}
