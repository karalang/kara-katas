// LeetCode #1903 bench -- Go: the star arm (five `LastIndex`
// probes and a slice) on 50 rounds of 100000 mostly-even digits
// with the only odd digit at index 9, so every probe scans nearly
// the whole string and the sliced answer is short.
package main

import (
	"fmt"
	"strings"
)

func largestOdd(num string) string {
	at := -1
	for _, d := range []string{"1", "3", "5", "7", "9"} {
		if i := strings.LastIndex(num, d); i > at {
			at = i
		}
	}
	if at < 0 {
		return ""
	}
	return num[:at+1]
}

func main() {
	var seed int64 = 1903
	var check int64
	for round := 0; round < 50; round++ {
		var b strings.Builder
		b.Grow(100000)
		for i := 0; i < 100000; i++ {
			seed = (seed*1103515245 + 12345) % 2147483648
			r := seed / 65536
			var d int64
			if i == 9 {
				d = 7
			} else if i == 0 {
				d = 2 + (r%4)*2
			} else {
				d = (r % 5) * 2
			}
			b.WriteByte(byte('0' + d))
		}
		got := largestOdd(b.String())
		var digitSum int64
		for i := 0; i < len(got); i++ {
			digitSum += int64(got[i] - '0')
		}
		check = (check*131 + int64(len(got))*1000 + digitSum) % 1000000007
	}
	fmt.Printf("50 rounds of 100000 digits: checksum %d\n", check)
}
