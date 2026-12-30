// Bench for LeetCode #3677: the star arm on
// 200000 cases generated in the loop. Each
// case takes two steps of the LCG seeded 3677,
// state = (state * 1103515245 + 12345) %
// 2147483648, giving a and b, and combines
// them as n = (a % 1000000) * 1000000000 +
// (b % 1000000000), so n ranges over
// 0..10^15, touching the constraint ceiling's
// scale. Each case runs the full star arm, the
// prefix-mirror closed form. Generation is
// inside the timed region for every
// implementation. The sink folds every answer
// as check = (check * 131 + ans) % 1000000007
// and prints "200000 cases: checksum N".
//

package main

import (
	"fmt"
	"math/bits"
)

func countBinaryPalindromes(n int64) int64 {
	if n == 0 {
		return 1
	}
	length := int64(bits.Len64(uint64(n)))
	half := (length + 1) / 2
	shift := length - half
	prefix := n >> shift
	m := length - 1
	var shorter int64
	if m == 0 {
		shorter = 0
	} else if m%2 == 0 {
		shorter = (1 << (m/2 + 1)) - 2
	} else {
		shorter = 3*(1<<(m/2)) - 2
	}
	x := prefix
	if length%2 != 0 {
		x = prefix / 2
	}
	var rev int64
	for i := int64(0); i < shift; i++ {
		rev = rev*2 + ((x >> i) & 1)
	}
	pal := (prefix << shift) | rev
	ans := 1 + shorter + (prefix - (1 << (half - 1)))
	if pal <= n {
		ans++
	}
	return ans
}

func main() {
	state := int64(3677)
	var check int64
	for c := 0; c < 200000; c++ {
		state = (state*1103515245 + 12345) % 2147483648
		a := state
		state = (state*1103515245 + 12345) % 2147483648
		b := state
		n := (a%1000000)*1000000000 + (b % 1000000000)
		ans := countBinaryPalindromes(n)
		check = (check*131 + ans) % 1000000007
	}
	fmt.Printf("200000 cases: checksum %d\n", check)
}
