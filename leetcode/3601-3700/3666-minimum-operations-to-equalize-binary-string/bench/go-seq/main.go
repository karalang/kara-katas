// Bench for LeetCode #3666: the star
// arm on 200 cases generated in the
// loop. Each case is a binary string
// of n = 20000 characters drawn from
// the LCG seeded 3666 -- state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536 --
// continuing across cases. The first
// draw of a case sets k = 1 + draw %
// 10; each character is then '0' on
// an even draw and '1' on an odd one,
// so about half the string is zeros
// and the small k makes the answer
// large when it exists at all: 146 of
// the 200 cases answer between 1 and
// 10154 operations and 54 are
// impossible, scanning the whole
// i loop to n. Every case counts all
// 20000 characters before the
// parity-and-capacity loop, so no
// case exits early. The work is the
// zero count and the i loop, on top
// of the same generation loop every
// implementation runs. Generation is
// inside the timed region for every
// implementation. The sink folds
// every answer as check = (check *
// 131 + answer + 2) % 1000000007 and
// prints "200 cases: checksum N".

package main

import "fmt"

func minOperations(s []byte, k int64) int64 {
	n := int64(len(s))
	var z int64
	for _, c := range s {
		if c == '0' {
			z++
		}
	}
	if z == 0 {
		return 0
	}
	if k <= 0 || k > n {
		return -1
	}
	for i := int64(1); i < n+1; i++ {
		if (i*k-z)%2 != 0 {
			continue
		}
		capZero := i - 1
		if i%2 == 1 {
			capZero = i
		}
		capOne := i - 1
		if i%2 == 0 {
			capOne = i
		}
		lo := i*k - (n-z)*capOne
		if lo < z {
			lo = z
		}
		hi := z * capZero
		if hi > i*k {
			hi = i * k
		}
		if (lo-z)%2 != 0 {
			lo++
		}
		if lo <= hi {
			return i
		}
	}
	return -1
}

func main() {
	state := int64(3666)
	var check int64
	for c := 0; c < 200; c++ {
		state = (state*1103515245 + 12345) %
			2147483648
		k := 1 + (state/65536)%10
		s := make([]byte, 0, 20000)
		for j := 0; j < 20000; j++ {
			state = (state*1103515245 + 12345) %
				2147483648
			if (state/65536)%2 == 0 {
				s = append(s, '0')
			} else {
				s = append(s, '1')
			}
		}
		ans := minOperations(s, k)
		check = (check*131 + ans + 2) % 1000000007
	}
	fmt.Printf("200 cases: checksum %d\n", check)
}
