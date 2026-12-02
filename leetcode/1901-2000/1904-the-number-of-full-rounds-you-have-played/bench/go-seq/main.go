// LeetCode #1904: The Number of Full Rounds You Have Played --
// the bench in Go: the ★ arm over 20000000 calls, as number_of_rounds.kara.
package main

import (
	"fmt"
	"strconv"
	"strings"
)

func minutes(t string) int64 {
	h, m, _ := strings.Cut(t, ":")
	hv, _ := strconv.ParseInt(h, 10, 64)
	mv, _ := strconv.ParseInt(m, 10, 64)
	return hv*60 + mv
}

func numberOfRounds(loginTime, logoutTime string) int64 {
	start := minutes(loginTime)
	end := minutes(logoutTime)
	if end < start {
		end += 24 * 60
	}
	return max(end/15-(start+14)/15, 0)
}

func main() {
	times := make([]string, 1440)
	for m := 0; m < 1440; m++ {
		times[m] = fmt.Sprintf("%02d:%02d", m/60, m%60)
	}
	var check int64
	for i := int64(0); i < 20000000; i++ {
		a := (check + i) % 1440
		b := (a + 1 + (check/7+i*13)%1439) % 1440
		check = (check*31 + numberOfRounds(times[a], times[b])) % 1000000007
	}
	fmt.Printf("20000000 calls: checksum %d\n", check)
}
