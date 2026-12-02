// LeetCode #1871: Jump Game VII -- the bench in Go: the same ★ algorithm
// and workload as can_reach.kara.
package main

import "fmt"

var seed int64 = 1871

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func canReach(s string, minJump, maxJump int) bool {
	n := len(s)
	reach := make([]bool, n)
	reach[0] = true
	open := 0
	for i := 1; i < n; i++ {
		if i >= minJump && reach[i-minJump] {
			open++
		}
		if i > maxJump && reach[i-maxJump-1] {
			open--
		}
		reach[i] = open > 0 && s[i] == '0'
	}
	return reach[n-1]
}

func main() {
	strings := make([]string, 0, 200)
	for k := 0; k < 200; k++ {
		lean := 5 + nextRandom()%5
		b := make([]byte, 10000)
		b[0] = '0'
		for i := 1; i < 10000; i++ {
			if nextRandom()%10 < lean {
				b[i] = '0'
			} else {
				b[i] = '1'
			}
		}
		strings = append(strings, string(b))
	}
	var check int64
	for call := int64(0); call < 10000; call++ {
		r := check*7 + call
		minJump := 1 + r%5
		maxJump := minJump + r/5%10
		add := int64(1)
		if canReach(strings[r%200], int(minJump), int(maxJump)) {
			add = 2
		}
		check = (check*31 + add) % 1000000007
	}
	fmt.Printf("10000 calls: checksum %d\n", check)
}
