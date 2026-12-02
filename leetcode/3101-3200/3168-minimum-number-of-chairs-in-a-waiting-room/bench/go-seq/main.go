// Mirror of chairs.kara's bench (the ★ arm).
package main

import "fmt"

var seed int64 = 3168

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func minimumChairs(s string) int64 {
	var inside, most int64
	for i := 0; i < len(s); i++ {
		if s[i] == 'E' {
			inside++
			most = max(most, inside)
		} else {
			inside--
		}
	}
	return most
}

func main() {
	strings := make([]string, 0, 200000)
	for t := int64(0); t < 200000; t++ {
		leave := t % 100
		s := make([]byte, 0, 50)
		inside := 0
		for i := 0; i < 50; i++ {
			if inside > 0 && nextRandom()%100 < leave {
				s = append(s, 'L')
				inside--
			} else {
				s = append(s, 'E')
				inside++
			}
		}
		strings = append(strings, string(s))
	}
	var total, check int64
	for r := 0; r < 4; r++ {
		for _, s := range strings {
			chairs := minimumChairs(s)
			total += chairs
			check = (check*31 + chairs) % 1000000007
		}
	}
	fmt.Printf("200000 strings of 50 events, 4 rounds: %d chairs, checksum %d\n", total, check)
}
