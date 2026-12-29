// Bench for LeetCode #3646: the star arm's
// enumeration precomputed once -- all 6986
// special palindromes of length at most 17,
// generated from every digit subset of 1..9
// with at most one odd digit, sorted and
// deduped -- then 800000 queries answered by
// binary search for the first special strictly
// greater than n. Queries come from the LCG
// seeded 3646 (state = (state * 1103515245 +
// 12345) % 2147483648, draw = state / 65536):
// four draws combine base-32768 into a value
// below 2^60, reduced modulo 10^15 + 1, so n
// ranges over the full constraint interval
// 0..10^15. Generation is inside the timed
// region for every implementation. The sink
// folds every answer as check = (check * 131
// + ans % 1000000007) % 1000000007 and prints
// "800000 cases: checksum N".
//

package main

import (
	"fmt"
	"sort"
)

func buildPalindrome(halfValue int64,
	halfLen int64, middle int64) int64 {
	var rev int64
	t := halfValue
	for t > 0 {
		rev = rev*10 + t%10
		t /= 10
	}
	value := halfValue
	if middle > 0 {
		value = value*10 + middle
	}
	var scale int64 = 1
	for i := int64(0); i < halfLen; i++ {
		scale *= 10
	}
	return value*scale + rev
}

func generateHalf(quotas []int64, pos int64,
	halfLen int64, halfValue int64,
	middle int64, out *[]int64) {
	if pos == halfLen {
		*out = append(*out, buildPalindrome(
			halfValue, halfLen, middle))
		return
	}
	for d := int64(1); d < 10; d++ {
		if quotas[d] > 0 {
			quotas[d]--
			generateHalf(quotas, pos+1, halfLen,
				halfValue*10+d, middle, out)
			quotas[d]++
		}
	}
}

func subsets(digit int64, sum int64,
	oddCount int64, middle int64,
	quotas []int64, out *[]int64) {
	if digit == 10 {
		if sum >= 1 && oddCount <= 1 {
			generateHalf(quotas, 0, sum/2, 0,
				middle, out)
		}
		return
	}
	subsets(digit+1, sum, oddCount, middle,
		quotas, out)
	if sum+digit <= 17 &&
		(digit%2 == 0 || oddCount == 0) {
		quotas[digit] = digit / 2
		nextMiddle := middle
		if digit%2 == 1 {
			nextMiddle = digit
		}
		subsets(digit+1, sum+digit,
			oddCount+digit%2, nextMiddle,
			quotas, out)
		quotas[digit] = 0
	}
}

func allSpecial() []int64 {
	out := []int64{}
	quotas := make([]int64, 10)
	subsets(1, 0, 0, 0, quotas, &out)
	sort.Slice(out, func(i, j int) bool {
		return out[i] < out[j]
	})
	dedup := []int64{}
	for i, value := range out {
		if i == 0 || value != out[i-1] {
			dedup = append(dedup, value)
		}
	}
	return dedup
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func main() {
	specials := allSpecial()
	var state int64 = 3646
	var check int64
	for q := 0; q < 800000; q++ {
		var value int64
		for i := 0; i < 4; i++ {
			value = value*32768 +
				nextRandom(&state)
		}
		n := value % 1000000000000001
		lo := 0
		hi := len(specials)
		for lo < hi {
			mid := (lo + hi) / 2
			if specials[mid] <= n {
				lo = mid + 1
			} else {
				hi = mid
			}
		}
		ans := specials[lo]
		check = (check*131 + ans%1000000007) %
			1000000007
	}
	fmt.Printf("800000 cases: checksum %d\n",
		check)
}
