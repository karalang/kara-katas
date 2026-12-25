// Bench for LeetCode #3582: the star
// arm on 100000 captions of length 150
// (the constraint ceiling), generated
// in the loop from the LCG (seed 3582,
// continuing across cases): each
// character from one draw t -- a space
// when t % 8 == 0, otherwise the letter
// (t / 8) % 26, uppercase exactly when
// (t / 208) % 2 == 1 -- so most tags
// hit the 100-character truncation.
// Generation is inside the timed region
// for every implementation. The sink
// folds every tag as in the harness:
// its length, then each character's
// code, every step check = (check * 131
// + got % 1000000007 + 1) % 1000000007,
// and prints "100000 cases: checksum
// N".

package main

import "fmt"

func generateTag(caption string) string {
	out := make([]byte, 0, 100)
	out = append(out, '#')
	inWord := false
	seenWord := false
	for i := 0; i < len(caption); i++ {
		if len(out) >= 100 {
			break
		}
		c := caption[i]
		alpha := (c >= 'a' && c <= 'z') ||
			(c >= 'A' && c <= 'Z')
		if alpha {
			if inWord {
				if c >= 'A' && c <= 'Z' {
					c += 32
				}
				out = append(out, c)
			} else if seenWord {
				if c >= 'a' && c <= 'z' {
					c -= 32
				}
				out = append(out, c)
				inWord = true
			} else {
				if c >= 'A' && c <= 'Z' {
					c += 32
				}
				out = append(out, c)
				seenWord = true
				inWord = true
			}
		} else {
			inWord = false
		}
	}
	return string(out)
}

func foldCheck(check, got int64) int64 {
	return (check*131 + got%1000000007 + 1) %
		1000000007
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(3582)
	var check int64
	for c := 0; c < 100000; c++ {
		caption := make([]byte, 0, 150)
		for i := 0; i < 150; i++ {
			t := nextRandom(&seed)
			if t%8 == 0 {
				caption = append(caption, ' ')
			} else if (t/208)%2 == 0 {
				caption = append(caption,
					byte(97+(t/8)%26))
			} else {
				caption = append(caption,
					byte(65+(t/8)%26))
			}
		}
		tag := generateTag(string(caption))
		check = foldCheck(check, int64(len(tag)))
		for i := 0; i < len(tag); i++ {
			check = foldCheck(check,
				int64(tag[i]))
		}
	}
	fmt.Printf("100000 cases: checksum %d\n", check)
}
