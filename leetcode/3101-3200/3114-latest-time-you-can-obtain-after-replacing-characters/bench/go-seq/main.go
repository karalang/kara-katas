// LeetCode #3114 bench -- the ★ arm: each '?' takes the largest digit
// that still leaves a valid time, left to right.
package main

import "fmt"

func findLatestTime(s string) string {
	t := []byte(s)
	if t[0] == '?' {
		if t[1] == '?' || t[1] <= '1' {
			t[0] = '1'
		} else {
			t[0] = '0'
		}
	}
	if t[1] == '?' {
		if t[0] == '1' {
			t[1] = '1'
		} else {
			t[1] = '9'
		}
	}
	if t[3] == '?' {
		t[3] = '5'
	}
	if t[4] == '?' {
		t[4] = '9'
	}
	return string(t)
}

func minutes(t string) int64 {
	return (int64(t[0]-'0')*10+int64(t[1]-'0'))*60 + int64(t[3]-'0')*10 + int64(t[4]-'0')
}

var seed int64 = 3114

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count := 1500000
	// a random valid time, each digit hidden behind '?' by a coin toss
	cases := make([]string, 0, count)
	for i := 0; i < count; i++ {
		total := nextRandom() % 720
		time := fmt.Sprintf("%02d:%02d", total/60, total%60)
		hidden := []byte(time)
		for k := range hidden {
			if hidden[k] != ':' && nextRandom()%2 == 0 {
				hidden[k] = '?'
			}
		}
		cases = append(cases, string(hidden))
	}
	check := int64(0)
	for _, s := range cases {
		check = (check*31 + minutes(findLatestTime(s))) % 1000000007
	}
	fmt.Printf("%d patterns: checksum %d\n", count, check)
}
