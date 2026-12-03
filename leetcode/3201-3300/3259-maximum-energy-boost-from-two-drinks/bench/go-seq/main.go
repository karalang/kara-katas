// LeetCode #3259 -- two running bests: the most energy over the hours so
// far ending with drink A this hour, and with drink B. Drinking A this
// hour follows A last hour, or B two hours ago with last hour lost to
// the switch. Four numbers carry the last two hours. O(n)

package main

import "fmt"

func maxEnergyBoost(a, b []int64) int64 {
	// (a1, b1): the bests ending at the last hour; (a2, b2): the hour before
	var a2, b2, a1, b1 int64
	for i := range a {
		withA := max(a1, b2) + a[i]
		withB := max(b1, a2) + b[i]
		a2, b2 = a1, b1
		a1, b1 = withA, withB
	}
	return max(a1, b1)
}

var seed int64 = 3259

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func randomDrinks(n int, high int64) []int64 {
	// n drinks of energy 1 to high; a value is drawn from two random
	// numbers, since one reaches only 32767
	drinks := make([]int64, 0, n)
	for i := 0; i < n; i++ {
		x := nextRandom()
		y := nextRandom()
		drinks = append(drinks, 1+(x*32768+y)%high)
	}
	return drinks
}

func main() {
	// 36 pairs of 100000 hours, the constraints' most, energy 1 to
	// 100000, all drawn before any is answered
	type benchCase struct{ a, b []int64 }
	cases := make([]benchCase, 0, 36)
	for c := 0; c < 36; c++ {
		a := randomDrinks(100000, 100000)
		b := randomDrinks(100000, 100000)
		cases = append(cases, benchCase{a, b})
	}
	total, check := int64(0), int64(0)
	for _, bc := range cases {
		best := maxEnergyBoost(bc.a, bc.b)
		total += best
		check = (check*31 + best) % 1000000007
	}
	fmt.Printf("36 pairs of 100000 hours: energy sum %d, checksum %d\n", total, check)
}
