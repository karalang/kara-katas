// LeetCode #3324 -- the bench in Go, the ★ arm: one buffer of bytes; for
// each letter of the target, key 1 puts an `a` on the end, and key 2
// moves the last letter on until it is the target's; the screen is
// copied out as a string after every press. 3200 targets of 400 letters.
package main

import (
	"fmt"
	"strings"
)

func stringSequence(target string) []string {
	var screen []byte
	var seen []string
	for i := 0; i < len(target); i++ {
		c := target[i]
		screen = append(screen, 'a')
		seen = append(seen, string(screen))
		for screen[len(screen)-1] != c {
			screen[len(screen)-1]++
			seen = append(seen, string(screen))
		}
	}
	return seen
}

var seed int64 = 3324

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func randomTarget(n int, top int64) string {
	letters := "abcdefghijklmnopqrstuvwxyz"
	var b strings.Builder
	for i := 0; i < n; i++ {
		at := nextRandom() % top
		b.WriteString(letters[at : at+1])
	}
	return b.String()
}

func main() {
	// 3200 targets of 400 letters, the constraints' most, drawn at random,
	// all before any is answered; each string folded by its length and
	// last letter
	var targets []string
	for i := 0; i < 3200; i++ {
		targets = append(targets, randomTarget(400, 26))
	}
	var total, check int64
	for _, target := range targets {
		for _, s := range stringSequence(target) {
			total++
			check = (check*31 + int64(len(s))*26 + int64(s[len(s)-1])) % 1000000007
		}
	}
	fmt.Printf("%d targets of 400 letters: %d strings, checksum %d\n", len(targets), total, check)
}
