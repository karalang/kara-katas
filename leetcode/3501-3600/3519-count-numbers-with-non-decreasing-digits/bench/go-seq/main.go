// LeetCode #3519 bench -- Go: the
// star arm (repeated string division to
// base b, then a tight / previous-digit /
// started digit DP, F(r) - F(l - 1)) on
// 400 queries. Each query draws two
// 100-digit decimal bounds from the LCG
// (seed 3519; first digit 1..9, then 99
// digits 0..9), orders them, then draws a
// base in 2..=10. Generation is inside
// the timed region for every
// implementation. The checksum folds each
// answer as check = (check * 131 + ans)
// % 1000000007.
package main

import "fmt"

func decimalDigits(s string) []int64 {
	digits := make([]int64, 0, len(s))
	for i := 0; i < len(s); i++ {
		digits = append(digits,
			int64(s[i]-'0'))
	}
	return digits
}

func isZeroDigits(digits []int64) bool {
	return len(digits) == 1 && digits[0] == 0
}

func divmodSmall(digits []int64,
	b int64) ([]int64, int64) {
	var quotient []int64
	var rem int64
	for _, d := range digits {
		cur := rem*10 + d
		q := cur / b
		rem = cur % b
		if len(quotient) > 0 || q > 0 {
			quotient = append(quotient, q)
		}
	}
	if len(quotient) == 0 {
		quotient = append(quotient, 0)
	}
	return quotient, rem
}

func toBaseDigits(s string, b int64) []int64 {
	digits := decimalDigits(s)
	if isZeroDigits(digits) {
		return digits
	}
	var reversed []int64
	for !isZeroDigits(digits) {
		var rem int64
		digits, rem = divmodSmall(digits, b)
		reversed = append(reversed, rem)
	}
	out := make([]int64, 0, len(reversed))
	for i := len(reversed) - 1; i >= 0; i-- {
		out = append(out, reversed[i])
	}
	return out
}

func decrementDecimal(s string) string {
	digits := decimalDigits(s)
	i := len(digits) - 1
	for digits[i] == 0 {
		digits[i] = 9
		i--
	}
	digits[i]--
	start := 0
	for start+1 < len(digits) &&
		digits[start] == 0 {
		start++
	}
	out := make([]byte, 0, len(digits)-start)
	for j := start; j < len(digits); j++ {
		out = append(out, byte('0'+digits[j]))
	}
	return string(out)
}

func badInput(l string, r string,
	b int64) bool {
	if b < 2 || b > 10 {
		return true
	}
	if len(l) == 0 || len(r) == 0 {
		return true
	}
	if len(l) != len(r) {
		return len(l) > len(r)
	}
	return l > r
}

func countLeqDigits(digits []int64,
	b int64) int64 {
	loose := make([]int64, b)
	var notStarted int64
	var tightPrev int64
	tightStarted := false
	tightAlive := true
	for _, lim := range digits {
		nextLoose := make([]int64, b)
		nextNotStarted := notStarted
		var prefix int64
		for d := int64(0); d < b; d++ {
			prefix = (prefix + loose[d]) %
				1000000007
			ways := prefix
			if d >= 1 {
				ways += notStarted
			}
			nextLoose[d] = ways % 1000000007
		}
		if tightAlive {
			for d := int64(0); d < lim; d++ {
				if !tightStarted {
					if d == 0 {
						nextNotStarted++
					} else {
						nextLoose[d]++
					}
				} else if d >= tightPrev {
					nextLoose[d]++
				}
			}
		}
		loose = nextLoose
		notStarted = nextNotStarted % 1000000007
		if tightAlive {
			if !tightStarted && lim == 0 {
			} else if !tightStarted {
				tightStarted = true
				tightPrev = lim
			} else if lim >= tightPrev {
				tightPrev = lim
			} else {
				tightAlive = false
			}
		}
	}
	total := notStarted
	for d := int64(0); d < b; d++ {
		total = (total + loose[d]) % 1000000007
	}
	if tightAlive {
		total = (total + 1) % 1000000007
	}
	return total
}

func countLeqString(s string, b int64) int64 {
	return countLeqDigits(toBaseDigits(s, b), b)
}

func countNumbers(l string, r string,
	b int64) int64 {
	if badInput(l, r, b) {
		return 0
	}
	ans := countLeqString(r, b)
	if l != "0" {
		ans -= countLeqString(
			decrementDecimal(l), b)
	}
	return (ans + 1000000007) % 1000000007
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func genBound(seed *int64) string {
	out := make([]byte, 0, 100)
	out = append(out,
		byte('0'+1+nextRandom(seed)%9))
	for i := 0; i < 99; i++ {
		out = append(out,
			byte('0'+nextRandom(seed)%10))
	}
	return string(out)
}

func main() {
	var seed int64 = 3519
	var check int64
	for q := 0; q < 400; q++ {
		l := genBound(&seed)
		r := genBound(&seed)
		b := 2 + nextRandom(&seed)%9
		var ans int64
		if r < l {
			ans = countNumbers(r, l, b)
		} else {
			ans = countNumbers(l, r, b)
		}
		check = (check*131 + ans) % 1000000007
	}
	fmt.Printf("400 queries: checksum %d\n", check)
}
