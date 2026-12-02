// LeetCode #1897: Redistribute Characters to Make All Strings Equal --
// the bench in Go: the ★ arm over 20000 calls on 20 lists of 100 words of
// 100 letters, built once, each call's list drawn from the checksum so far.
package main

import "fmt"

func makeEqual(words []string) bool {
	n := int64(len(words))
	var counts [26]int64
	for _, w := range words {
		for i := 0; i < len(w); i++ {
			counts[w[i]-'a']++
		}
	}
	for _, c := range counts {
		if c%n != 0 {
			return false
		}
	}
	return true
}

var seed int64 = 1897

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	cases := make([][]string, 0, 20)
	for c := 0; c < 20; c++ {
		base := make([]byte, 100)
		for i := range base {
			base[i] = byte('a' + nextRandom()%26)
		}
		words := make([][]byte, 100)
		for k := range words {
			w := append([]byte(nil), base...)
			for i := 99; i >= 1; i-- {
				j := nextRandom() % int64(i+1)
				w[i], w[j] = w[j], w[i]
			}
			words[k] = w
		}
		if c%2 == 1 {
			k := nextRandom() % 100
			at := nextRandom() % 100
			words[k][at] = byte('a' + nextRandom()%26)
		}
		list := make([]string, 100)
		for k, w := range words {
			list[k] = string(w)
		}
		cases = append(cases, list)
	}
	var check int64
	for call := int64(0); call < 20000; call++ {
		ok := makeEqual(cases[(check*7+call)%20])
		v := int64(1)
		if ok {
			v = 2
		}
		check = (check*31 + v) % 1000000007
	}
	fmt.Printf("20000 calls: checksum %d\n", check)
}
