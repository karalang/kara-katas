// Bench for LeetCode #3638: the star arm
// on 100 queries, each at the constraint
// ceiling of n = 100000, generated in the
// loop from the LCG seeded 3638 -- state
// = (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536 --
// continuing across queries. Each parcel
// weight is 1 + draw % 1000000, uniform
// in 1..1000000, inside the 1..1000000000
// constraint range, so shipments close
// every few parcels and the answer per
// query is in the tens of thousands.
// Generation is inside the timed region
// for every implementation. The sink
// folds every answer as check = (check *
// 131 + answer) % 1000000007 and prints
// "100 cases: checksum N".
//

package main

import "fmt"

func maxBalancedShipments(weight []int64) int64 {
	var ans int64
	var mx int64
	open := false
	for _, x := range weight {
		if open && x < mx {
			ans++
			open = false
		} else {
			if !open || x > mx {
				mx = x
			}
			open = true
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
	var state int64 = 3638
	var check int64
	for q := 0; q < 100; q++ {
		weight := make([]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			weight = append(weight,
				1+nextRandom(&state)%1000000)
		}
		got := maxBalancedShipments(weight)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("100 cases: checksum %d\n", check)
}
