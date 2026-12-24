// LeetCode #3490 bench -- Go: the star arm
// (memoized recursive digit DP over the bound
// digits, state (pos, tight, started, has_zero,
// sum, capped prod), pow10 shortcut for started
// has_zero non-tight states, answer F(r) -
// F(l - 1)) on 50 random ranges from the LCG
// (seed 3490): each range draws l in [1, 10^9)
// and a width in [0, 10^8) from two LCG draws
// apiece (one draw tops out at 32767), r capped
// at 999999999. Generation is inside the timed
// region. The checksum folds in each answer as
// (check * 131 + got) % 1000000007.
package main

import "fmt"

func capProduct(prod int64) int64 {
	p := prod
	if p == 0 {
		return 0
	}
	for p%128 == 0 {
		p /= 2
	}
	for p%243 == 0 {
		p /= 3
	}
	for p%125 == 0 {
		p /= 5
	}
	for p%343 == 0 {
		p /= 7
	}
	return p
}

func pow10(n int64) int64 {
	var result int64 = 1
	for i := int64(0); i < n; i++ {
		result *= 10
	}
	return result
}

type state struct {
	pos     int64
	started bool
	hasZero bool
	sum     int64
	prod    int64
}

func countUptoRec(digits []int64, pos int64, tight bool,
	started bool, hasZero bool, sum int64, prod int64,
	memo map[state]int64) int64 {
	if pos == int64(len(digits)) {
		if started && (hasZero || prod%sum == 0) {
			return 1
		}
		return 0
	}
	if started && hasZero && !tight {
		return pow10(int64(len(digits)) - pos)
	}
	key := state{pos, started, hasZero, sum, prod}
	if !tight {
		if cached, ok := memo[key]; ok {
			return cached
		}
	}
	var limit int64 = 9
	if tight {
		limit = digits[pos]
	}
	var total int64
	for d := int64(0); d <= limit; d++ {
		nextTight := tight && d == limit
		switch {
		case !started && d == 0:
			total += countUptoRec(digits, pos+1, nextTight,
				false, false, 0, 1, memo)
		case !started:
			total += countUptoRec(digits, pos+1, nextTight,
				true, false, d, d, memo)
		case d == 0:
			total += countUptoRec(digits, pos+1, nextTight,
				true, true, sum, 0, memo)
		default:
			total += countUptoRec(digits, pos+1, nextTight,
				true, hasZero, sum+d, capProduct(prod*d), memo)
		}
	}
	if !tight {
		memo[key] = total
	}
	return total
}

func countUpto(x int64) int64 {
	if x <= 0 {
		return 0
	}
	var digits []int64
	rest := x
	for rest > 0 {
		digits = append(digits, rest%10)
		rest /= 10
	}
	for i, j := 0, len(digits)-1; i < j; i, j = i+1, j-1 {
		digits[i], digits[j] = digits[j], digits[i]
	}
	memo := make(map[state]int64)
	return countUptoRec(digits, 0, true, false, false, 0, 1, memo)
}

func beautifulNumbers(l int64, r int64) int64 {
	return countUpto(r) - countUpto(l-1)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3490
	var check int64
	for c := 0; c < 50; c++ {
		d1 := nextRandom(&seed)
		d2 := nextRandom(&seed)
		l := 1 + (d1*32768+d2)%999999999
		d3 := nextRandom(&seed)
		d4 := nextRandom(&seed)
		width := (d3*32768 + d4) % 100000000
		r := l + width
		if r > 999999999 {
			r = 999999999
		}
		check = (check*131 + beautifulNumbers(l, r)) % 1000000007
	}
	fmt.Printf("50 random cases: checksum %d\n", check)
}
