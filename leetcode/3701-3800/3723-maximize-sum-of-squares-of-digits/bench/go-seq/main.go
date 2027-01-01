// Bench for LeetCode #3723: the star
// arm on 300 cases generated in the
// loop, each num in 2000..8000 then sum
// in 1..30000, from the LCG seeded 3723
// (state = (state * 1103515245 + 12345)
// % 2147483648, draw = state / 65536),
// continuing across cases. Each case
// builds the count-form answer (9s, at
// most one partial digit, zeros, or ""
// when sum > 9 * num); generation is
// inside the timed region for every
// implementation. The sink folds each
// answer string with fold_str
// (fold(check, len), then fold(acc,
// code) per character, fold(c, v) =
// (c * 131 + v) % 1000000007) and prints
// "300 cases: checksum N".
// Untested: no Go toolchain here.
//
package main

import (
	"fmt"
	"strings"
)

func maximizeSumOfSquaresOfDigits(num int64, sum int64) string {
	if sum < 0 || sum > 9*num {
		return ""
	}
	nines := sum / 9
	rem := sum % 9
	zeros := num - nines
	var b strings.Builder
	b.WriteString(strings.Repeat("9", int(nines)))
	if rem > 0 {
		b.WriteByte(byte('0' + rem))
		zeros -= 1
	}
	b.WriteString(strings.Repeat("0", int(zeros)))
	return b.String()
}

func main() {
	var seed int64 = 3723
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	var check int64 = 0
	for c := 0; c < 300; c++ {
		num := 2000 + next()%6001
		sum := 1 + next()%30000
		ans := maximizeSumOfSquaresOfDigits(num, sum)
		check = (check*131 + int64(len(ans))) % 1000000007
		for i := 0; i < len(ans); i++ {
			check = (check*131 + int64(ans[i])) % 1000000007
		}
	}
	fmt.Printf("300 cases: checksum %d\n", check)
}
