// Bench for LeetCode #3606: the star
// arm on 16 cases generated in the
// loop. Each case has n = 20000
// coupons drawn from the LCG seeded
// 3606 -- state = (state * 1103515245
// + 12345) % 2147483648, draw = state
// / 65536 -- continuing across cases.
// Per coupon: code length 4 + draw %
// 9, then that many characters from
// the 64-char alphabet A-Za-z0-9_@
// (so about one code in eight
// contains '@' and is invalid),
// business line options[draw % 6]
// over the four valid lines plus
// "invalid" and "Electronics", and
// active exactly when draw % 4 != 0.
// Generation is inside the timed
// region for every implementation.
// The sink folds each result as in
// the harness -- result length, then
// per code its length and char codes,
// fold(check, v) = (check * 131 + v)
// % 1000000007 -- and prints "16
// cases: checksum N".

package main

import (
	"fmt"
	"sort"
)

func starRank(line string) int64 {
	switch line {
	case "electronics":
		return 0
	case "grocery":
		return 1
	case "pharmacy":
		return 2
	case "restaurant":
		return 3
	default:
		return -1
	}
}

func starValidCode(code string) bool {
	if len(code) == 0 {
		return false
	}
	for _, c := range code {
		ok := (c >= 'a' && c <= 'z') ||
			(c >= 'A' && c <= 'Z') ||
			(c >= '0' && c <= '9') ||
			c == '_'
		if !ok {
			return false
		}
	}
	return true
}

type pair struct {
	rank int64
	code string
}

func validateCoupons(code []string,
	businessLine []string,
	isActive []bool) []string {
	n := len(code)
	if len(businessLine) < n {
		n = len(businessLine)
	}
	if len(isActive) < n {
		n = len(isActive)
	}
	pairs := []pair{}
	for i := 0; i < n; i++ {
		rank := starRank(businessLine[i])
		if isActive[i] && rank >= 0 &&
			starValidCode(code[i]) {
			pairs = append(pairs,
				pair{rank, code[i]})
		}
	}
	sort.Slice(pairs, func(a, b int) bool {
		if pairs[a].rank != pairs[b].rank {
			return pairs[a].rank <
				pairs[b].rank
		}
		return pairs[a].code < pairs[b].code
	})
	out := make([]string, len(pairs))
	for i, p := range pairs {
		out[i] = p.code
	}
	return out
}

func fold(check int64, val int64) int64 {
	return (check*131 + val) % 1000000007
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	alphabet := []rune(
		"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_@")
	options := []string{"electronics",
		"grocery", "pharmacy", "restaurant",
		"invalid", "Electronics"}
	n := int64(20000)
	state := int64(3606)
	var check int64
	for c := 0; c < 16; c++ {
		code := []string{}
		line := []string{}
		active := []bool{}
		for i := int64(0); i < n; i++ {
			length := 4 + nextRandom(&state)%9
			cs := []rune{}
			for j := int64(0); j < length; j++ {
				cs = append(cs, alphabet[nextRandom(&state)%64])
			}
			code = append(code, string(cs))
			line = append(line, options[nextRandom(&state)%6])
			active = append(active, nextRandom(&state)%4 != 0)
		}
		ans := validateCoupons(code, line, active)
		check = fold(check, int64(len(ans)))
		for _, s := range ans {
			check = fold(check, int64(len(s)))
			for _, ch := range s {
				check = fold(check, int64(ch))
			}
		}
	}
	fmt.Printf("16 cases: checksum %d\n", check)
}
