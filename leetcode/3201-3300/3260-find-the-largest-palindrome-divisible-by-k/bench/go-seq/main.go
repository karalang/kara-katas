// LeetCode #3260 -- a greedy over the digit pairs, outermost first, with
// a table that says which remainders the pairs further in can still
// make. Pair i is the digit at i and its mirror at n - 1 - i, worth
// (10^i + 10^(n-1-i)) mod k for each unit of the digit, or just 10^i
// for the middle digit of an odd length. reach[i][r]: the pairs i and
// further in can sum to r mod k. Each pair takes the largest digit that
// leaves the rest a reachable remainder. O(n k)

package main

import (
	"fmt"
	"strconv"
	"strings"
)

func largestPalindrome(n, k int) string {
	pairs := (n + 1) / 2
	// power[i] = 10^i mod k
	power := make([]int, n)
	power[0] = 1 % k
	for i := 1; i < n; i++ {
		power[i] = power[i-1] * 10 % k
	}
	weight := make([]int, pairs)
	for i := 0; i < pairs; i++ {
		if i == n-1-i {
			weight[i] = power[i]
		} else {
			weight[i] = (power[i] + power[n-1-i]) % k
		}
	}
	reach := make([][]bool, pairs+1)
	for i := range reach {
		reach[i] = make([]bool, k)
	}
	reach[pairs][0] = true
	for i := pairs - 1; i >= 0; i-- {
		for r := 0; r < k; r++ {
			if reach[i+1][r] {
				for d := 0; d < 10; d++ {
					reach[i][(r+d*weight[i])%k] = true
				}
			}
		}
	}
	digits := make([]int, n)
	// the remainder the pairs from i on still have to make
	need := 0
	for i := 0; i < pairs; i++ {
		d := 9
		for !reach[i+1][((need-d*weight[i])%k+k)%k] {
			d--
		}
		digits[i] = d
		digits[n-1-i] = d
		need = ((need-d*weight[i])%k + k) % k
	}
	parts := make([]string, 0, n)
	for _, d := range digits {
		parts = append(parts, strconv.Itoa(d))
	}
	return strings.Join(parts, "")
}

func fold(s string) int64 {
	// a hash of a long answer: its digits folded left to right
	h := int64(0)
	for _, c := range s {
		h = (h*131 + int64(c-'0') + 1) % 1000000007
	}
	return h
}

func main() {
	// every k from 1 to 9 at 100000 digits, the constraints' most, and
	// the three lengths below it
	check, nines := int64(0), int64(0)
	for _, n := range []int{100000, 99999, 99998, 99997} {
		for k := 1; k < 10; k++ {
			s := largestPalindrome(n, k)
			nines += int64(strings.Count(s, "9"))
			check = (check*31 + fold(s)) % 1000000007
		}
	}
	fmt.Printf("9 divisors at 4 lengths: %d nines, checksum %d\n", nines, check)
}
