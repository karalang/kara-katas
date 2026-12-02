// LeetCode #2564 bench, Go: the ★ arm (every value of up to 30 bits
// mapped to its first shortest place, then each query looked up) over 20
// strings of 5000 bits, 10 passes.
package main

import "fmt"

var seed int64 = 2564

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wideRandom() int64 {
	hi := nextRandom()
	return hi*32768 + nextRandom()
}

func substringXorQueries(s string, queries [][2]int64) [][2]int64 {
	n := len(s)
	first := map[int64][2]int64{}
	for i := 0; i < n; i++ {
		if s[i] == '0' {
			if _, ok := first[0]; !ok {
				first[0] = [2]int64{int64(i), int64(i)}
			}
			continue
		}
		var value int64
		for j := i; j < min(n, i+30); j++ {
			value = value*2 + int64(s[j]-'0')
			if _, ok := first[value]; !ok {
				first[value] = [2]int64{int64(i), int64(j)}
			}
		}
	}
	answer := make([][2]int64, len(queries))
	for k, q := range queries {
		if p, ok := first[q[0]^q[1]]; ok {
			answer[k] = p
		} else {
			answer[k] = [2]int64{-1, -1}
		}
	}
	return answer
}

func main() {
	strings := make([][]byte, 20)
	for k := range strings {
		strings[k] = make([]byte, 5000)
		for i := range strings[k] {
			if nextRandom()%2 == 0 {
				strings[k][i] = '1'
			} else {
				strings[k][i] = '0'
			}
		}
	}
	n := int64(len(strings))
	var check int64
	for pass := int64(0); pass < 10; pass++ {
		for k := range strings {
			at := nextRandom() % 5000
			if strings[k][at] == '0' {
				strings[k][at] = '1'
			} else {
				strings[k][at] = '0'
			}
		}
		start := check % n
		for i := int64(0); i < n; i++ {
			qs := make([][2]int64, 100)
			for k := range qs {
				a := wideRandom() % 1048576
				qs[k] = [2]int64{a, wideRandom() % 1048576}
			}
			s := string(strings[(start+i)%n])
			for _, p := range substringXorQueries(s, qs) {
				check = (check*31 + (p[0]+1)*7 + p[1] + 1 + pass) % 1000000007
			}
		}
	}
	fmt.Printf("10 passes over 20 strings of 5000 bits: checksum %d\n", check)
}
