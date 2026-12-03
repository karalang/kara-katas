// Mirror of swap.kara (the ★ arm) and its bench.
package main

import "fmt"

func getSmallestString(s string) string {
	digits := []rune(s)
	for i := 0; i < len(digits)-1; i++ {
		a := digits[i] - '0'
		b := digits[i+1] - '0'
		if a > b && a%2 == b%2 {
			digits[i], digits[i+1] = digits[i+1], digits[i]
			break
		}
	}
	return string(digits)
}

var seed int64 = 3216

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	var strs []string
	for t := 0; t < 1000; t++ {
		width := 2 + nextRandom()%9
		low := nextRandom() % (11 - width)
		digits := make([]rune, 100)
		for i := range digits {
			digits[i] = rune('0' + low + nextRandom()%width)
		}
		strs = append(strs, string(digits))
	}
	var total, check int64
	for r := 0; r < 1200; r++ {
		for t, s := range strs {
			out := getSmallestString(s)
			d := int64(out[(t+r)%100])
			total += d
			check = (check*31 + d) % 1000000007
		}
	}
	fmt.Printf("1000 strings of 100 digits, 1200 rounds: digit sum %d, checksum %d\n", total, check)
}
