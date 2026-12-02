// LeetCode #1849: Splitting a String Into Descending Consecutive Values --
// the bench in Go: the ★ arm over 5 * 10^5 calls on one list of 10^4
// strings of up to 20 digits, built once, half a run of values from up to
// 32767 down, as many as fit, half 20 digits from 0 to 2, each call's
// string drawn from the checksum so far. Each call is handed the string
// itself, not a copy.
package main

import (
	"fmt"
	"strconv"
)

func restDescends(digits []int64, at int, prev int64) bool {
	if at == len(digits) {
		return true
	}
	value := int64(0)
	for end := at; end < len(digits); end++ {
		value = value*10 + digits[end]
		if value == prev-1 && restDescends(digits, end+1, value) {
			return true
		}
		if value >= prev {
			return false
		}
	}
	return false
}

func splitString(s string) bool {
	digits := make([]int64, len(s))
	for i := 0; i < len(s); i++ {
		digits[i] = int64(s[i] - '0')
	}
	first := int64(0)
	for end := 0; end < len(digits)-1; end++ {
		first = first*10 + digits[end]
		if first >= 10000000000 {
			return false
		}
		if restDescends(digits, end+1, first) {
			return true
		}
	}
	return false
}

var seed int64 = 1849

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	strings := make([]string, 0, 10000)
	for i := 0; i < 10000; i++ {
		s := ""
		if i%2 == 0 {
			value := nextRandom()
			for value >= 0 && len(s)+len(strconv.FormatInt(value, 10)) <= 20 {
				s += strconv.FormatInt(value, 10)
				value--
			}
		} else {
			b := make([]byte, 20)
			for j := range b {
				b[j] = byte('0' + nextRandom()%3)
			}
			s = string(b)
		}
		strings = append(strings, s)
	}
	check := int64(0)
	for call := int64(0); call < 500000; call++ {
		split := splitString(strings[(check*7+call)%10000])
		if split {
			check = (check*31 + 2) % 1000000007
		} else {
			check = (check*31 + 1) % 1000000007
		}
	}
	fmt.Printf("500000 calls: checksum %d\n", check)
}
